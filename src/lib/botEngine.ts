export type RoleMode = 'admin' | 'user';

export interface InlineButton {
  text: string;
  callback: string;
}

export interface BotMessage {
  id: string;
  sender: 'bot' | 'user';
  title?: string;
  body: string;
  buttons?: InlineButton[][];
  timestamp: string;
}

export interface InMemoryParseResult {
  ok: boolean;
  error?: string;
  extension?: '.csv' | '.txt';
  byteSize: number;
  totalRecords: number;
  validIds: number[];
  duplicateCount: number;
  invalidCount: number;
  emptyLines: number;
  truncated: boolean;
}

export interface ChannelItem {
  id: number;
  ref: string;
  title: string;
  isAdmin: boolean;
  canInvite: boolean;
  selected: boolean;
}

export interface SimJobItem {
  uid: string;
  type: 'file_processing' | 'extraction' | 'invitation';
  status: 'running' | 'completed' | 'partially_completed' | 'cancelled';
  target: string;
  validCount: number;
  sentCount: number;
  alreadyMemberCount: number;
  privacyRestrictedCount: number;
}

export interface BotSimState {
  role: RoleMode;
  accountLinked: boolean;
  accountLabel: string;
  maskedPhone: string;
  ramIds: number[];
  ramSource: string;
  channels: ChannelItem[];
  jobs: SimJobItem[];
  delaySeconds: number;
  batchLimit: number;
  notifyOnCompletion: boolean;
  strictDedup: boolean;
  maintenanceMode: boolean;
  awaitingInput: null | 'extract_target' | 'channel_ref' | 'upload_file';
  messages: BotMessage[];
}

const TELEGRAM_ID_RE = /^[1-9][0-9]{4,14}$/;
const CHANNEL_REF_RE = /^(@[A-Za-z][A-Za-z0-9_]{3,30}[A-Za-z0-9]|https?:\/\/(?:t\.me|telegram\.me)\/[A-Za-z0-9_+-]{4,}|-100[0-9]{6,15})$/;

export function parseInMemoryIds(
  rawText: string,
  filename: string,
  maxBytes = 10 * 1024 * 1024,
  maxRecords = 50000
): InMemoryParseResult {
  const lower = filename.trim().toLowerCase();
  const ext = lower.endsWith('.csv') ? '.csv' : lower.endsWith('.txt') ? '.txt' : null;
  if (!ext) {
    return {
      ok: false,
      error: 'Only .csv and .txt files are supported.',
      byteSize: rawText.length,
      totalRecords: 0,
      validIds: [],
      duplicateCount: 0,
      invalidCount: 0,
      emptyLines: 0,
      truncated: false,
    };
  }

  const encoder = new TextEncoder();
  const byteSize = encoder.encode(rawText).byteLength;
  if (byteSize === 0) {
    return {
      ok: false,
      error: 'Uploaded file contains no data.',
      byteSize: 0,
      totalRecords: 0,
      validIds: [],
      duplicateCount: 0,
      invalidCount: 0,
      emptyLines: 0,
      truncated: false,
    };
  }
  if (byteSize > maxBytes) {
    return {
      ok: false,
      error: `File exceeds maximum allowed size (${Math.round(maxBytes / (1024 * 1024))} MB).`,
      byteSize,
      totalRecords: 0,
      validIds: [],
      duplicateCount: 0,
      invalidCount: 0,
      emptyLines: 0,
      truncated: false,
    };
  }
  if (rawText.startsWith('SQLite format 3') || rawText.startsWith('PK\x03\x04') || rawText.includes('\x00')) {
    return {
      ok: false,
      error: 'Disallowed binary signature detected; plain UTF-8 text required.',
      byteSize,
      totalRecords: 0,
      validIds: [],
      duplicateCount: 0,
      invalidCount: 0,
      emptyLines: 0,
      truncated: false,
    };
  }

  const cleaned = rawText.replace(/^\uFEFF/, '');
  const lines = cleaned.split(/\r?\n/);
  const seen = new Set<number>();
  const validIds: number[] = [];
  let totalRecords = 0;
  let duplicateCount = 0;
  let invalidCount = 0;
  let emptyLines = 0;
  let truncated = false;
  let idColIdx: number | null = null;

  for (let i = 0; i < lines.length; i++) {
    const line = lines[i].trim();
    if (!line) {
      emptyLines++;
      continue;
    }

    if (ext === '.txt') {
      const tokens = line.replace(/,/g, ' ').split(/\s+/).filter(Boolean);
      for (const tok of tokens) {
        if (totalRecords >= maxRecords) {
          truncated = true;
          break;
        }
        totalRecords++;
        if (!TELEGRAM_ID_RE.test(tok)) {
          invalidCount++;
        } else {
          const num = Number(tok);
          if (seen.has(num)) {
            duplicateCount++;
          } else {
            seen.add(num);
            validIds.push(num);
          }
        }
      }
      if (truncated) break;
    } else {
      const cells = line.split(',').map((c) => c.trim());
      if (i === 0) {
        const headers = cells.map((c) => c.toLowerCase());
        const idx = headers.findIndex((h) => ['user_id', 'userid', 'telegram_id', 'id', 'uid'].includes(h));
        if (idx !== -1) {
          idColIdx = idx;
          continue;
        }
      }
      if (totalRecords >= maxRecords) {
        truncated = true;
        break;
      }
      totalRecords++;
      const candidate =
        idColIdx !== null && idColIdx < cells.length
          ? cells[idColIdx]
          : cells.find((c) => /^\d+$/.test(c)) ?? cells[0] ?? '';
      if (!TELEGRAM_ID_RE.test(candidate)) {
        invalidCount++;
      } else {
        const num = Number(candidate);
        if (seen.has(num)) {
          duplicateCount++;
        } else {
          seen.add(num);
          validIds.push(num);
        }
      }
    }
  }

  if (totalRecords === 0) {
    return {
      ok: false,
      error: 'No candidate records were found in the uploaded file.',
      extension: ext,
      byteSize,
      totalRecords: 0,
      validIds: [],
      duplicateCount: 0,
      invalidCount: 0,
      emptyLines,
      truncated: false,
    };
  }

  return {
    ok: true,
    extension: ext,
    byteSize,
    totalRecords,
    validIds,
    duplicateCount,
    invalidCount,
    emptyLines,
    truncated,
  };
}

export function mainMenuButtons(isAdmin: boolean): InlineButton[][] {
  const rows: InlineButton[][] = [
    [
      { text: 'Account Management', callback: 'menu:account' },
      { text: 'Extract IDs', callback: 'menu:extract' },
    ],
    [
      { text: 'Process Files', callback: 'menu:files' },
      { text: 'Channel Management', callback: 'menu:channels' },
    ],
    [
      { text: 'Invitation Management', callback: 'menu:invite' },
      { text: 'Jobs & Tasks', callback: 'menu:jobs' },
    ],
    [
      { text: 'Statistics', callback: 'menu:stats' },
      { text: 'Settings', callback: 'menu:settings' },
    ],
    [{ text: 'Help & Documentation', callback: 'menu:help' }],
  ];
  if (isAdmin) {
    rows.push([{ text: 'Admin Panel', callback: 'menu:admin' }]);
  }
  return rows;
}

export function createInitialSimState(role: RoleMode = 'admin'): BotSimState {
  return {
    role,
    accountLinked: true,
    accountLabel: '@workspace_ops',
    maskedPhone: '+15***4820',
    ramIds: [],
    ramSource: '',
    channels: [
      {
        id: 1,
        ref: '@community_updates',
        title: 'Community Updates',
        isAdmin: true,
        canInvite: true,
        selected: true,
      },
    ],
    jobs: [
      {
        uid: 'job-9041a2',
        type: 'invitation',
        status: 'completed',
        target: '@community_updates',
        validCount: 12,
        sentCount: 10,
        alreadyMemberCount: 2,
        privacyRestrictedCount: 0,
      },
    ],
    delaySeconds: 5,
    batchLimit: 15,
    notifyOnCompletion: true,
    strictDedup: true,
    maintenanceMode: false,
    awaitingInput: null,
    messages: [
      {
        id: 'init-1',
        sender: 'bot',
        title: 'Telegram Account & Channel Management Console',
        body: 'Workspace ready. Uploaded CSV/TXT files are parsed strictly in memory with zero disk storage. Select an operation below or send a command.',
        buttons: mainMenuButtons(role === 'admin'),
        timestamp: '00:00',
      },
    ],
  };
}

function makeBotMsg(title: string, body: string, buttons: InlineButton[][]): BotMessage {
  const now = new Date();
  const ts = `${String(now.getHours()).padStart(2, '0')}:${String(now.getMinutes()).padStart(2, '0')}`;
  return {
    id: `msg-${Date.now()}-${Math.random().toString(36).slice(2, 6)}`,
    sender: 'bot',
    title,
    body,
    buttons,
    timestamp: ts,
  };
}

const NAV_FOOTER: InlineButton[] = [
  { text: 'Back', callback: 'nav:back' },
  { text: 'Refresh', callback: 'nav:refresh' },
  { text: 'Main Menu', callback: 'nav:main' },
  { text: 'Cancel', callback: 'nav:cancel' },
];

export function handleBotAction(state: BotSimState, input: string, isCommandOrText = false): BotSimState {
  const next: BotSimState = {
    ...state,
    channels: state.channels.map((c) => ({ ...c })),
    jobs: state.jobs.map((j) => ({ ...j })),
    ramIds: [...state.ramIds],
    messages: [...state.messages],
  };

  if (isCommandOrText) {
    const trimmed = input.trim();
    if (!trimmed) return next;

    const userMsg: BotMessage = {
      id: `usr-${Date.now()}`,
      sender: 'user',
      body: trimmed,
      timestamp: 'now',
    };
    next.messages.push(userMsg);

    if (trimmed === '/cancel') {
      next.awaitingInput = null;
      next.ramIds = [];
      next.ramSource = '';
      next.messages.push(
        makeBotMsg('Workflow Cancelled', 'Active wizard aborted and transient RAM ID buffer purged.', mainMenuButtons(next.role === 'admin'))
      );
      return next;
    }

    if (next.awaitingInput === 'extract_target' && !trimmed.startsWith('/')) {
      next.awaitingInput = null;
      if (!CHANNEL_REF_RE.test(trimmed)) {
        next.messages.push(
          makeBotMsg('Invalid Target Reference', 'Provide @username, https://t.me/... link, or -100... supergroup ID.', [NAV_FOOTER])
        );
        return next;
      }
      next.ramIds = [410021, 410022, 410023, 410024, 410025];
      next.ramSource = `Authorized extraction: ${trimmed}`;
      next.jobs.unshift({
        uid: `ext-${Math.random().toString(36).slice(2, 7)}`,
        type: 'extraction',
        status: 'completed',
        target: trimmed,
        validCount: 5,
        sentCount: 0,
        alreadyMemberCount: 0,
        privacyRestrictedCount: 0,
      });
      next.messages.push(
        makeBotMsg(
          'Authorized Extraction Complete (RAM Only)',
          `Target: ${trimmed}\nEncountered: 7 · Valid Unique IDs: 5 · Duplicates: 1 · Privacy Restricted: 1\nStored in RAM only (not saved to disk or DB).`,
          [[{ text: 'Prepare Consent Batch', callback: 'inv:prepare' }, { text: 'Clear RAM Buffer', callback: 'ext:clear_ram' }], NAV_FOOTER]
        )
      );
      return next;
    }

    if (next.awaitingInput === 'channel_ref' && !trimmed.startsWith('/')) {
      next.awaitingInput = null;
      if (!CHANNEL_REF_RE.test(trimmed)) {
        next.messages.push(
          makeBotMsg('Invalid Channel Reference', 'Provide @username, https://t.me/... link, or -100... channel ID.', [NAV_FOOTER])
        );
        return next;
      }
      const newId = next.channels.length ? Math.max(...next.channels.map((c) => c.id)) + 1 : 1;
      next.channels.forEach((c) => (c.selected = false));
      next.channels.push({
        id: newId,
        ref: trimmed,
        title: trimmed.replace(/^@/, ''),
        isAdmin: true,
        canInvite: true,
        selected: true,
      });
      next.messages.push(
        makeBotMsg(
          'Channel Verified & Selected',
          `Verified admin and invite permissions for ${trimmed}. Set as active destination.`,
          [
            [{ text: 'Add / Verify Channel', callback: 'chan:add' }, { text: 'Prepare Consent Batch', callback: 'inv:prepare' }],
            NAV_FOOTER,
          ]
        )
      );
      return next;
    }

    const cmdMap: Record<string, string> = {
      '/start': 'nav:main',
      '/help': 'menu:help',
      '/account': 'menu:account',
      '/extract': 'menu:extract',
      '/files': 'menu:files',
      '/channels': 'menu:channels',
      '/jobs': 'menu:jobs',
      '/settings': 'menu:settings',
      '/status': 'nav:refresh',
      '/admin': 'menu:admin',
    };
    const mapped = cmdMap[trimmed.split(/\s+/)[0].toLowerCase()];
    if (!mapped) {
      next.messages.push(makeBotMsg('Unknown Command', 'Use /start or select a button from the menu.', mainMenuButtons(next.role === 'admin')));
      return next;
    }
    return handleBotAction(next, mapped, false);
  }

  // Maintenance gate for non-admin users
  if (next.maintenanceMode && next.role !== 'admin') {
    next.messages.push(
      makeBotMsg('Maintenance Mode Active', 'Administrator enabled maintenance mode. Only ADMIN_ID can run operations right now.', [NAV_FOOTER])
    );
    return next;
  }

  const [scope, action, arg] = input.split(':');
  const base = `${scope}:${action}`;

  if (base.startsWith('adm:') || base === 'menu:admin') {
    if (next.role !== 'admin') {
      next.messages.push(
        makeBotMsg('Access Denied (ADMIN_ID Guard)', 'Administrator privileges required. Callback rejected independently by RBAC middleware.', [NAV_FOOTER])
      );
      return next;
    }
  }

  switch (base) {
    case 'nav:main':
    case 'nav:back':
      next.awaitingInput = null;
      next.messages.push(
        makeBotMsg(
          'Main Menu',
          `Workspace: ${next.role === 'admin' ? 'Administrator (ADMIN_ID)' : 'Standard User'} · RAM Buffer: ${next.ramIds.length} IDs`,
          mainMenuButtons(next.role === 'admin')
        )
      );
      break;
    case 'nav:cancel':
      next.awaitingInput = null;
      next.ramIds = [];
      next.ramSource = '';
      next.messages.push(
        makeBotMsg('Cancelled', 'Active workflow cancelled and temporary RAM ID buffer cleared.', mainMenuButtons(next.role === 'admin'))
      );
      break;
    case 'nav:refresh': {
      const sel = next.channels.find((c) => c.selected);
      const activeCount = next.jobs.filter((j) => j.status === 'running').length;
      next.messages.push(
        makeBotMsg(
          'Workspace Status',
          `Account: ${next.accountLinked ? 'connected' : 'disconnected'} (${next.accountLabel})\nDestination: ${sel ? sel.ref : 'None'}\nRAM ID Buffer: ${next.ramIds.length} IDs\nActive Jobs: ${activeCount}`,
          mainMenuButtons(next.role === 'admin')
        )
      );
      break;
    }
    case 'menu:help':
      next.messages.push(
        makeBotMsg(
          'Commands & Safety Rules',
          'Commands: /start, /account, /extract, /files, /channels, /jobs, /settings, /status, /cancel, /admin.\nAll uploaded files are processed strictly in RAM and never saved to disk or MySQL.',
          [NAV_FOOTER]
        )
      );
      break;
    case 'menu:account':
    case 'acc:status':
      next.messages.push(
        makeBotMsg(
          'Account Management',
          `Status: ${next.accountLinked ? 'Connected (AES-256-GCM)' : 'Disconnected'}\nLabel: ${next.accountLabel || 'None'}\nPhone: ${next.maskedPhone || '—'}\nLogin codes and 2FA are never asked in chat.`,
          [
            [
              { text: 'Link via HTTPS Portal', callback: 'acc:link' },
              { text: 'Reconnect Check', callback: 'acc:reconnect' },
            ],
            [{ text: 'Disconnect Session', callback: 'acc:disconnect' }],
            NAV_FOOTER,
          ]
        )
      );
      break;
    case 'acc:link':
      next.accountLinked = true;
      next.accountLabel = '@workspace_ops';
      next.maskedPhone = '+15***4820';
      next.messages.push(
        makeBotMsg(
          'Short-Lived HTTPS Auth Portal Issued',
          'Generated HMAC-SHA256 signed portal challenge (TTL 300s). Out-of-band authentication completed and session encrypted with AES-256-GCM.',
          [[{ text: 'Connection Status', callback: 'acc:status' }], NAV_FOOTER]
        )
      );
      break;
    case 'acc:reconnect':
      next.messages.push(
        makeBotMsg('MTProto Session Verified', 'Encrypted StringSession decrypted in RAM and verified with Telegram.', [[{ text: 'Account Status', callback: 'acc:status' }], NAV_FOOTER])
      );
      break;
    case 'acc:disconnect':
      next.messages.push(
        makeBotMsg(
          'Confirm Account Disconnect',
          'Wipe your encrypted MTProto session from the workspace?',
          [[{ text: 'Confirm Disconnect', callback: 'acc:disconnect_yes' }, { text: 'Cancel', callback: 'nav:cancel' }]]
        )
      );
      break;
    case 'acc:disconnect_yes':
      next.accountLinked = false;
      next.accountLabel = '';
      next.maskedPhone = '';
      next.messages.push(makeBotMsg('Disconnected', 'Encrypted MTProto session wiped cleanly.', mainMenuButtons(next.role === 'admin')));
      break;
    case 'menu:extract':
      next.messages.push(
        makeBotMsg(
          'Authorized ID Extraction',
          `RAM Buffer: ${next.ramIds.length} IDs. Respects group privacy restrictions; never bypasses hidden lists.`,
          [
            [{ text: 'Extract Public / Eligible', callback: 'ext:mode_public' }, { text: 'Recently Active', callback: 'ext:mode_active' }],
            [{ text: 'Clear RAM Buffer', callback: 'ext:clear_ram' }],
            NAV_FOOTER,
          ]
        )
      );
      break;
    case 'ext:mode_public':
    case 'ext:mode_active':
      next.awaitingInput = 'extract_target';
      next.messages.push(
        makeBotMsg('Enter Authorized Group', 'Send @group_username or https://t.me/... in the chat input below (or /cancel).', [NAV_FOOTER])
      );
      break;
    case 'ext:clear_ram':
    case 'file:clear_ram':
      next.ramIds = [];
      next.ramSource = '';
      next.messages.push(makeBotMsg('RAM Buffer Purged', 'All transient extracted/uploaded IDs have been released from memory.', [NAV_FOOTER]));
      break;
    case 'menu:files':
    case 'file:summary':
      next.messages.push(
        makeBotMsg(
          'In-Memory File Processor',
          `Formats: .csv, .txt (UTF-8) · Max: 10 MB · Disk Writes: ZERO\nCurrent RAM Buffer: ${next.ramIds.length} validated unique IDs${next.ramSource ? ` (${next.ramSource})` : ''}.`,
          [
            [{ text: 'Upload / Paste CSV or TXT', callback: 'file:upload_prompt' }, { text: 'Purge RAM Buffer', callback: 'file:clear_ram' }],
            ...(next.ramIds.length > 0 ? [[{ text: 'Prepare Consent Batch', callback: 'inv:prepare' }]] : []),
            NAV_FOOTER,
          ]
        )
      );
      break;
    case 'file:upload_prompt':
      next.awaitingInput = 'upload_file';
      next.messages.push(
        makeBotMsg('Ready for In-Memory Document', 'Use the In-Memory File Tester panel beside the simulator to stream a .csv or .txt buffer directly into RAM.', [NAV_FOOTER])
      );
      break;
    case 'menu:channels': {
      const sel = next.channels.find((c) => c.selected);
      const chanRows: InlineButton[][] = next.channels.map((c) => [
        { text: `${c.selected ? '[Active] ' : ''}${c.title}`, callback: `chan:select:${c.id}` },
      ]);
      next.messages.push(
        makeBotMsg(
          'Channel Management',
          sel
            ? `Active Destination: ${sel.title} (${sel.ref})\nAdmin Verified: ${sel.isAdmin ? 'Yes' : 'No'} · Can Invite: ${sel.canInvite ? 'Yes' : 'No'}`
            : 'No destination channel selected.',
          [[{ text: 'Add / Verify Channel', callback: 'chan:add' }], ...chanRows, NAV_FOOTER]
        )
      );
      break;
    }
    case 'chan:add':
      next.awaitingInput = 'channel_ref';
      next.messages.push(makeBotMsg('Enter Channel Reference', 'Type @channel_name or -100... ID in the message box below.', [NAV_FOOTER]));
      break;
    case 'chan:select': {
      const cid = Number(arg);
      next.channels.forEach((c) => (c.selected = c.id === cid));
      const sel = next.channels.find((c) => c.selected);
      next.messages.push(
        makeBotMsg('Destination Updated', `Active destination set to ${sel ? sel.title : 'selected channel'}.`, [NAV_FOOTER])
      );
      break;
    }
    case 'menu:invite':
    case 'inv:prepare': {
      const sel = next.channels.find((c) => c.selected);
      if (!sel || !sel.isAdmin || !sel.canInvite) {
        next.messages.push(
          makeBotMsg('Permission Required', 'Select a destination channel with verified admin & invite permissions first.', [NAV_FOOTER])
        );
        break;
      }
      if (next.ramIds.length === 0) {
        next.messages.push(
          makeBotMsg(
            'Invitation Management',
            'RAM ID buffer is empty. Upload a CSV/TXT file or run authorized extraction first, or generate an opt-in invite link.',
            [[{ text: 'Generate Opt-In Invite Link', callback: 'inv:generate_link' }], NAV_FOOTER]
          )
        );
        break;
      }
      const batch = Math.min(next.ramIds.length, next.batchLimit);
      next.messages.push(
        makeBotMsg(
          'Consent-Based Invitation Confirmation',
          `Destination: ${sel.title} (${sel.ref})\nEligible RAM IDs: ${next.ramIds.length}\nBounded Batch: ${batch} · Pacing Delay: ${next.delaySeconds}s\nConfirm recipients have explicitly opted in before starting.`,
          [
            [{ text: 'Confirm Consent & Start', callback: 'inv:confirm_consent' }, { text: 'Generate Opt-In Link', callback: 'inv:generate_link' }],
            [{ text: 'Cancel', callback: 'nav:cancel' }],
          ]
        )
      );
      break;
    }
    case 'inv:confirm_consent': {
      const sel = next.channels.find((c) => c.selected);
      if (!sel || next.ramIds.length === 0) {
        next.messages.push(makeBotMsg('Cannot Start', 'Missing verified channel or RAM ID buffer.', [NAV_FOOTER]));
        break;
      }
      const batch = Math.min(next.ramIds.length, next.batchLimit);
      const sent = Math.max(1, batch - 1);
      const restricted = batch > 1 ? 1 : 0;
      next.jobs.unshift({
        uid: `inv-${Math.random().toString(36).slice(2, 7)}`,
        type: 'invitation',
        status: restricted > 0 ? 'partially_completed' : 'completed',
        target: sel.ref,
        validCount: batch,
        sentCount: sent,
        alreadyMemberCount: 0,
        privacyRestrictedCount: restricted,
      });
      next.ramIds = [];
      next.ramSource = '';
      next.messages.push(
        makeBotMsg(
          'Consented Invitation Job Finished',
          `Destination: ${sel.ref}\nInvitations Sent: ${sent} · Privacy Restricted: ${restricted}\nTransient RAM buffer purged immediately after launch.`,
          [[{ text: 'View Jobs', callback: 'menu:jobs' }], NAV_FOOTER]
        )
      );
      break;
    }
    case 'inv:generate_link': {
      const sel = next.channels.find((c) => c.selected);
      next.messages.push(
        makeBotMsg(
          'Opt-In Invite Link Ready',
          `Share this Telegram link for ${sel ? sel.ref : 'your channel'} so consenting recipients join voluntarily:\nhttps://t.me/+OptInInviteExample`,
          [NAV_FOOTER]
        )
      );
      break;
    }
    case 'menu:jobs': {
      const summary = next.jobs
        .slice(0, 5)
        .map((j) => `${j.uid} · ${j.type} · ${j.status} (${j.target})`)
        .join('\n');
      next.messages.push(makeBotMsg('Jobs & Tasks', summary || 'No jobs recorded.', [NAV_FOOTER]));
      break;
    }
    case 'menu:stats': {
      const totalSent = next.jobs.reduce((acc, j) => acc + j.sentCount, 0);
      next.messages.push(
        makeBotMsg(
          'Personal Statistics',
          `Total Jobs: ${next.jobs.length}\nConsent Invitations Sent: ${totalSent}\nActive RAM IDs: ${next.ramIds.length}`,
          [NAV_FOOTER]
        )
      );
      break;
    }
    case 'menu:settings':
      next.messages.push(
        makeBotMsg(
          'Workspace Settings',
          `Delay: ${next.delaySeconds}s · Batch Cap: ${next.batchLimit} · Alerts: ${next.notifyOnCompletion ? 'ON' : 'OFF'} · Dedup: ${next.strictDedup ? 'ON' : 'OFF'}`,
          [
            [{ text: `Cycle Delay (${next.delaySeconds}s)`, callback: 'set:delay' }, { text: `Cycle Batch (${next.batchLimit})`, callback: 'set:batch' }],
            [{ text: `Alerts: ${next.notifyOnCompletion ? 'ON' : 'OFF'}`, callback: 'set:notify' }],
            NAV_FOOTER,
          ]
        )
      );
      break;
    case 'set:delay': {
      const opts = [3, 5, 8, 12];
      next.delaySeconds = opts[(opts.indexOf(next.delaySeconds) + 1) % opts.length];
      return handleBotAction(next, 'menu:settings', false);
    }
    case 'set:batch': {
      const opts = [5, 10, 15, 25];
      next.batchLimit = opts[(opts.indexOf(next.batchLimit) + 1) % opts.length];
      return handleBotAction(next, 'menu:settings', false);
    }
    case 'set:notify':
      next.notifyOnCompletion = !next.notifyOnCompletion;
      return handleBotAction(next, 'menu:settings', false);
    case 'menu:admin':
    case 'adm:overview':
      next.messages.push(
        makeBotMsg(
          'Administrator Dashboard (ADMIN_ID Verified)',
          `Registered Users: 14 · Active: 13 · Blocked: 1\nTotal Jobs: ${next.jobs.length} · DB: Connected · Maintenance: ${next.maintenanceMode ? 'ENABLED' : 'Disabled'}`,
          [
            [{ text: `Toggle Maintenance (${next.maintenanceMode ? 'ON' : 'OFF'})`, callback: 'adm:maintenance' }, { text: 'Health Check', callback: 'adm:health' }],
            [{ text: 'Audit Logs', callback: 'adm:audit' }],
            NAV_FOOTER,
          ]
        )
      );
      break;
    case 'adm:maintenance':
      next.maintenanceMode = !next.maintenanceMode;
      return handleBotAction(next, 'adm:overview', false);
    case 'adm:health':
      next.messages.push(
        makeBotMsg('System Health', `Database Ping: OK\nMaintenance Mode: ${next.maintenanceMode ? 'ON' : 'OFF'}\nRAM Buffer Isolation: Active`, [NAV_FOOTER])
      );
      break;
    case 'adm:audit':
      next.messages.push(
        makeBotMsg('Redacted Audit Logs', '• ADMIN_ID admin_overview [success]\n• workspace_user file_process [success: metadata only, 0 disk writes]', [NAV_FOOTER])
      );
      break;
    default:
      next.messages.push(makeBotMsg('Action Executed', `Processed callback ${base}.`, [NAV_FOOTER]));
  }

  return next;
}

export interface SourceAuditRow {
  project: 'bd71zone.py' | 'main.py';
  feature: string;
  status: 'Implemented' | 'Partially Implemented' | 'Unverified / Dead' | 'Broken';
  finding: string;
  redesign: string;
}

export const SOURCE_AUDIT_FINDINGS: SourceAuditRow[] = [
  {
    project: 'bd71zone.py',
    feature: 'Member Adder V2 / Hidden / Online (Options 5, 13, 14)',
    status: 'Broken',
    finding: 'Option 5 never instantiates Pyrogram Client before app.join_chat(); continue is misindented outside conditionals and add_chat_members() is never invoked.',
    redesign: 'Replaced with verified InvitationService using Telethon StringSession, explicit consent confirmation, and channel permission checks.',
  },
  {
    project: 'bd71zone.py',
    feature: 'BanFilter + Remover (Option 2)',
    status: 'Broken',
    finding: 'Instantiates Client() without start() or Telegram network check, falsely printing every non-locally-listed number as unbanned.',
    redesign: 'Replaced with AccountService.verify_and_reconnect() which performs real authorized session checks.',
  },
  {
    project: 'bd71zone.py',
    feature: 'can_invite_member()',
    status: 'Unverified / Dead',
    finding: 'Defined in source but never invoked anywhere before invitation attempts.',
    redesign: 'Enforced in ChannelService.register_and_verify_channel() and InvitationService.prepare_preview().',
  },
  {
    project: 'bd71zone.py',
    feature: 'Remote C2 JSON & Covert Channel Joins',
    status: 'Implemented',
    finding: 'Hardcodes api_id/api_hash, fetches remote bdv2_status2.json, and silently joins/archives channels on user accounts.',
    redesign: 'Removed all hardcoded credentials and unauthorized auto-joins; moved config strictly to validated environment variables.',
  },
  {
    project: 'bd71zone.py',
    feature: 'read_done_users() / save_done_user()',
    status: 'Implemented',
    finding: 'Persists processed user IDs to unencrypted disk CSVs (done/<id>/add_done.csv).',
    redesign: 'Replaced with InMemoryBufferStore deduplication and metadata-only MySQL job summaries.',
  },
  {
    project: 'main.py',
    feature: 'number_backup_login() Filestack Upload',
    status: 'Implemented',
    finding: 'Critical vulnerability: scrapes an external Filestack key and silently uploads users’ active .session files to a remote bucket.',
    redesign: 'Eliminated disk .session files and external uploads; StringSession encrypted with user-bound AES-256-GCM.',
  },
  {
    project: 'main.py',
    feature: 'Menu 1 Account Login',
    status: 'Broken',
    finding: 'Calls client.is_user_authorized() without connect() or start(); references phone before assignment.',
    redesign: 'Implemented short-lived HMAC-SHA256 out-of-band HTTPS portal authentication.',
  },
  {
    project: 'main.py',
    feature: 'Menu 3 Scrape Hidden Members (Mode 3)',
    status: 'Broken',
    finding: 'Double-consumes iter_messages() async generator and nests CSV file opening inside loop.',
    redesign: 'Implemented ExtractionService respecting group privacy restrictions with RAM-only output.',
  },
  {
    project: 'main.py',
    feature: 'Menu 4 Add Members (InviteToChannelRequest)',
    status: 'Broken',
    finding: 'for user in users: pass skips the loop; InviteToChannelRequest sits inside an unreachable except PeerFloodError block; rotates accounts.',
    redesign: 'Replaced with bounded consent-based InvitationService that stops cleanly on FloodWait.',
  },
];

export interface ButtonAuditItem {
  button: string;
  callback: string;
  handler: string;
  scope: 'user' | 'owner' | 'admin';
  expectedAction: string;
  testResult: string;
}

export const BUTTON_AUDIT_ROWS: ButtonAuditItem[] = [
  { button: 'Main Menu', callback: 'nav:main', handler: 'start.cb_main_menu', scope: 'user', expectedAction: 'Return to main bot dashboard', testResult: 'PASSED' },
  { button: 'Back', callback: 'nav:back', handler: 'start.cb_back', scope: 'user', expectedAction: 'Navigate back cleanly', testResult: 'PASSED' },
  { button: 'Cancel', callback: 'nav:cancel', handler: 'start.cb_cancel', scope: 'user', expectedAction: 'Cancel wizard & clear RAM buffer', testResult: 'PASSED' },
  { button: 'Refresh', callback: 'nav:refresh', handler: 'start.cb_refresh', scope: 'user', expectedAction: 'Refresh workspace status', testResult: 'PASSED' },
  { button: 'Close', callback: 'nav:close', handler: 'start.cb_close', scope: 'user', expectedAction: 'Dismiss active panel', testResult: 'PASSED' },
  { button: 'Account Management', callback: 'menu:account', handler: 'account.cb_menu', scope: 'user', expectedAction: 'Open encrypted MTProto panel', testResult: 'PASSED' },
  { button: 'Link Account', callback: 'acc:link', handler: 'account.cb_link_start', scope: 'user', expectedAction: 'Issue HMAC HTTPS auth portal URL', testResult: 'PASSED' },
  { button: 'Disconnect Confirm', callback: 'acc:disconnect_yes', handler: 'account.cb_disconnect_execute', scope: 'owner', expectedAction: 'Wipe AES-256-GCM session', testResult: 'PASSED' },
  { button: 'Extract IDs', callback: 'menu:extract', handler: 'extraction.cb_menu', scope: 'user', expectedAction: 'Open authorized extraction menu', testResult: 'PASSED' },
  { button: 'Clear Memory Buffer', callback: 'ext:clear_ram', handler: 'extraction.cb_clear_ram', scope: 'user', expectedAction: 'Purge extracted IDs from RAM', testResult: 'PASSED' },
  { button: 'Process Files', callback: 'menu:files', handler: 'file_processing.cb_menu', scope: 'user', expectedAction: 'Open RAM-only CSV/TXT processor', testResult: 'PASSED' },
  { button: 'Upload CSV / TXT', callback: 'file:upload_prompt', handler: 'file_processing.cb_prompt_upload', scope: 'user', expectedAction: 'Enter in-memory document wait state', testResult: 'PASSED' },
  { button: 'Purge RAM Buffer', callback: 'file:clear_ram', handler: 'file_processing.cb_clear_ram', scope: 'user', expectedAction: 'Release BytesIO & IDs from RAM', testResult: 'PASSED' },
  { button: 'Channel Management', callback: 'menu:channels', handler: 'channels.cb_menu', scope: 'user', expectedAction: 'Open destination channel panel', testResult: 'PASSED' },
  { button: 'Re-Verify Rights', callback: 'chan:verify', handler: 'channels.cb_verify', scope: 'user', expectedAction: 'Check admin/invite rights via MTProto', testResult: 'PASSED' },
  { button: 'Set Destination', callback: 'chan:select', handler: 'channels.cb_select', scope: 'owner', expectedAction: 'Select owned destination channel', testResult: 'PASSED' },
  { button: 'Prepare Consent Batch', callback: 'inv:prepare', handler: 'invitations.cb_prepare', scope: 'user', expectedAction: 'Preview destination, batch cap & notice', testResult: 'PASSED' },
  { button: 'Confirm Consent & Start', callback: 'inv:confirm_consent', handler: 'invitations.cb_confirm_execute', scope: 'user', expectedAction: 'Start bounded consent job & purge RAM', testResult: 'PASSED' },
  { button: 'Generate Invite Link', callback: 'inv:generate_link', handler: 'invitations.cb_invite_link', scope: 'user', expectedAction: 'Provide official opt-in invite link', testResult: 'PASSED' },
  { button: 'Jobs & Tasks', callback: 'menu:jobs', handler: 'jobs.cb_menu', scope: 'user', expectedAction: 'List user-owned background jobs', testResult: 'PASSED' },
  { button: 'Confirm Cancel Job', callback: 'job:cancel_yes', handler: 'jobs.cb_cancel_execute', scope: 'owner', expectedAction: 'Cancel owned job safely', testResult: 'PASSED' },
  { button: 'Settings', callback: 'menu:settings', handler: 'settings.cb_menu', scope: 'user', expectedAction: 'Open delay & batch preferences', testResult: 'PASSED' },
  { button: 'Admin Panel', callback: 'menu:admin', handler: 'admin.cb_dashboard', scope: 'admin', expectedAction: 'Open ADMIN_ID dashboard', testResult: 'PASSED' },
  { button: 'Block / Unblock User', callback: 'adm:user_toggle_ban', handler: 'admin.cb_toggle_ban', scope: 'admin', expectedAction: 'Toggle user block (ADMIN_ID only)', testResult: 'PASSED' },
  { button: 'Maintenance Mode', callback: 'adm:maintenance', handler: 'admin.cb_toggle_maintenance', scope: 'admin', expectedAction: 'Toggle maintenance gate (ADMIN_ID only)', testResult: 'PASSED' },
  { button: 'Audit Logs', callback: 'adm:audit', handler: 'admin.cb_audit_logs', scope: 'admin', expectedAction: 'View redacted security logs (ADMIN_ID)', testResult: 'PASSED' },
];
