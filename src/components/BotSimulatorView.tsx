import React, { useEffect, useRef, useState } from 'react';
import { Send, Trash2, Upload, ShieldAlert, CheckCircle2 } from 'lucide-react';
import {
  BotSimState,
  InMemoryParseResult,
  handleBotAction,
  parseInMemoryIds,
} from '../lib/botEngine';

interface BotSimulatorViewProps {
  simState: BotSimState;
  setSimState: React.Dispatch<React.SetStateAction<BotSimState>>;
}

const QUICK_COMMANDS = [
  '/start',
  '/account',
  '/files',
  '/channels',
  '/jobs',
  '/settings',
  '/status',
  '/admin',
  '/cancel',
];

const SAMPLE_CSV = `username,user_id,consent_status
alice_m,440192831,opted_in
bob_k,440192832,opted_in
alice_dup,440192831,opted_in
invalid_row,not_an_id,unknown
carol_t,440192833,opted_in`;

export function BotSimulatorView({ simState, setSimState }: BotSimulatorViewProps) {
  const [commandInput, setCommandInput] = useState('');
  const [filename, setFilename] = useState('consented_members.csv');
  const [fileContent, setFileContent] = useState(SAMPLE_CSV);
  const [lastParse, setLastParse] = useState<InMemoryParseResult | null>(null);
  const feedRef = useRef<HTMLDivElement | null>(null);

  useEffect(() => {
    if (feedRef.current) {
      feedRef.current.scrollTop = feedRef.current.scrollHeight;
    }
  }, [simState.messages.length]);

  const sendCommand = (text: string) => {
    if (!text.trim()) return;
    setSimState((prev) => handleBotAction(prev, text, true));
    setCommandInput('');
  };

  const clickCallback = (callback: string) => {
    setSimState((prev) => handleBotAction(prev, callback, false));
  };

  const handleFileUploadInput = (e: React.ChangeEvent<HTMLInputElement>) => {
    const file = e.target.files?.[0];
    if (!file) return;
    setFilename(file.name);
    const reader = new FileReader();
    reader.onload = () => {
      const content = typeof reader.result === 'string' ? reader.result : '';
      setFileContent(content);
      runInMemoryParse(content, file.name);
    };
    reader.readAsText(file);
  };

  const runInMemoryParse = (raw: string, name: string) => {
    const result = parseInMemoryIds(raw, name);
    setLastParse(result);
    if (!result.ok) {
      setSimState((prev) => ({
        ...prev,
        messages: [
          ...prev.messages,
          {
            id: `err-${Date.now()}`,
            sender: 'bot',
            title: 'In-Memory File Rejected',
            body: result.error ?? 'Validation failed.',
            timestamp: 'now',
          },
        ],
      }));
      return;
    }

    setSimState((prev) => ({
      ...prev,
      ramIds: result.validIds,
      ramSource: `In-memory ${result.extension?.toUpperCase()} (${name})`,
      awaitingInput: null,
      jobs: [
        {
          uid: `file-${Math.random().toString(36).slice(2, 7)}`,
          type: 'file_processing',
          status: 'completed',
          target: `In-memory ${result.extension}`,
          validCount: result.validIds.length,
          sentCount: 0,
          alreadyMemberCount: 0,
          privacyRestrictedCount: 0,
        },
        ...prev.jobs,
      ],
      messages: [
        ...prev.messages,
        {
          id: `fileok-${Date.now()}`,
          sender: 'bot',
          title: 'In-Memory Processing Complete',
          body: `Format: ${result.extension} · Bytes Read: ${result.byteSize}\nRecords Scanned: ${result.totalRecords} · Valid Unique IDs: ${result.validIds.length}\nDuplicates Removed: ${result.duplicateCount} · Invalid: ${result.invalidCount}\nOriginal document bytes released; zero disk or DB storage used.`,
          buttons: [
            [
              { text: 'Prepare Consent Batch', callback: 'inv:prepare' },
              { text: 'Purge RAM Buffer', callback: 'file:clear_ram' },
            ],
            [{ text: 'Main Menu', callback: 'nav:main' }],
          ],
          timestamp: 'now',
        },
      ],
    }));
  };

  const activeChannel = simState.channels.find((c) => c.selected);

  return (
    <div className="grid grid-cols-1 lg:grid-cols-12 gap-6 items-start">
      {/* Left 7 columns: Interactive Telegram Bot Interface */}
      <section
        aria-label="Telegram Bot Chat Simulator"
        className="lg:col-span-7 bg-white border border-slate-200 rounded-xl overflow-hidden flex flex-col"
      >
        <div className="px-5 py-3.5 border-b border-slate-200 flex items-center justify-between gap-4">
          <div>
            <h2 className="text-base font-semibold text-slate-900">Telegram Bot Control Interface</h2>
            <p className="text-xs text-slate-500 mt-0.5">
              Active Role: {simState.role === 'admin' ? 'Administrator (ADMIN_ID)' : 'Standard User'} · Maintenance: {simState.maintenanceMode ? 'Enabled' : 'Disabled'}
            </p>
          </div>
          <button
            type="button"
            onClick={() => clickCallback('nav:main')}
            className="px-3 py-1.5 text-xs font-medium text-slate-700 bg-slate-100 hover:bg-slate-200 rounded-lg transition-colors whitespace-nowrap shrink-0"
          >
            Reset to Main Menu
          </button>
        </div>

        {/* Quick Command Strip */}
        <div className="px-5 py-2.5 border-b border-slate-100 bg-slate-50/70 flex flex-wrap gap-1.5">
          {QUICK_COMMANDS.map((cmd) => (
            <button
              key={cmd}
              type="button"
              onClick={() => sendCommand(cmd)}
              className="px-2.5 py-1 text-xs font-mono font-medium text-slate-700 bg-white border border-slate-200 hover:border-blue-500 hover:text-blue-700 rounded-md transition-colors whitespace-nowrap shrink-0"
            >
              {cmd}
            </button>
          ))}
        </div>

        {/* Message Feed */}
        <div ref={feedRef} className="p-5 space-y-4 max-h-[520px] overflow-y-auto bg-slate-100/70" data-testid="bot-message-feed">
          {simState.messages.map((msg) => (
            <div
              key={msg.id}
              className={`flex flex-col ${msg.sender === 'user' ? 'items-end' : 'items-start'}`}
            >
              <div
                className={`max-w-[92%] rounded-xl px-4 py-3 text-sm ${
                  msg.sender === 'user'
                    ? 'bg-blue-600 text-white'
                    : 'bg-white shadow-xs text-slate-800'
                }`}
              >
                {msg.title && (
                  <p className="font-semibold text-slate-900 mb-1.5">{msg.title}</p>
                )}
                <p className="whitespace-pre-line leading-relaxed text-[13px]">{msg.body}</p>
              </div>

              {msg.buttons && msg.buttons.length > 0 && (
                <div className="mt-2 w-full max-w-[92%] space-y-1.5">
                  {msg.buttons.map((row, rIdx) => (
                    <div key={rIdx} className="grid gap-1.5" style={{ gridTemplateColumns: `repeat(${row.length}, minmax(0, 1fr))` }}>
                      {row.map((btn) => (
                        <button
                          key={`${msg.id}-${btn.callback}-${btn.text}`}
                          type="button"
                          onClick={() => clickCallback(btn.callback)}
                          className="px-3 py-2 text-xs font-medium text-slate-800 bg-white border border-slate-200 hover:border-blue-600 hover:text-blue-700 rounded-lg transition-colors text-center truncate"
                        >
                          {btn.text}
                        </button>
                      ))}
                    </div>
                  ))}
                </div>
              )}
            </div>
          ))}
        </div>

        {/* Command / Wizard Input */}
        <form
          onSubmit={(e) => {
            e.preventDefault();
            sendCommand(commandInput);
          }}
          className="p-4 border-t border-slate-200 bg-white flex items-center gap-2"
        >
          <label htmlFor="bot-command-input" className="sr-only">
            Telegram message or command
          </label>
          <input
            id="bot-command-input"
            type="text"
            value={commandInput}
            onChange={(e) => setCommandInput(e.target.value)}
            placeholder={
              simState.awaitingInput === 'extract_target'
                ? 'Enter @group_username or https://t.me/...'
                : simState.awaitingInput === 'channel_ref'
                  ? 'Enter @channel_username or -100...'
                  : 'Type a command (/start, /files, /admin) or reply...'
            }
            className="flex-1 px-3.5 py-2 text-sm bg-slate-50 border border-slate-200 rounded-lg focus:outline-none focus:ring-2 focus:ring-blue-600 focus:bg-white"
          />
          <button
            type="submit"
            className="inline-flex items-center gap-1.5 px-4 py-2 text-sm font-medium text-white bg-blue-600 hover:bg-blue-700 rounded-lg transition-colors whitespace-nowrap shrink-0"
          >
            <Send className="w-4 h-4" />
            <span>Send</span>
          </button>
        </form>
      </section>

      {/* Right 5 columns: In-Memory File Processor + Ephemeral Workspace State */}
      <div className="lg:col-span-5 space-y-6">
        <section
          aria-label="In-Memory CSV and TXT Processor"
          className="bg-white border border-slate-200 rounded-xl p-5 space-y-4"
        >
          <div>
            <h2 className="text-base font-semibold text-slate-900">In-Memory Document Stream Tester</h2>
            <p className="text-xs text-slate-500 mt-1">
              Simulates <code className="text-slate-700">InMemoryFileService.process_bytes_stream()</code> strictly in RAM. Zero disk or database writes.
            </p>
          </div>

          <div className="grid grid-cols-1 sm:grid-cols-2 gap-3">
            <div>
              <label htmlFor="sim-filename" className="block text-xs font-medium text-slate-700 mb-1">
                Document Filename
              </label>
              <input
                id="sim-filename"
                type="text"
                value={filename}
                onChange={(e) => setFilename(e.target.value)}
                className="w-full px-3 py-2 text-xs font-mono bg-slate-50 border border-slate-200 rounded-lg focus:outline-none focus:ring-2 focus:ring-blue-600"
              />
            </div>
            <div>
              <label htmlFor="sim-file-upload" className="block text-xs font-medium text-slate-700 mb-1">
                Load Local CSV / TXT
              </label>
              <label
                htmlFor="sim-file-upload"
                className="w-full inline-flex items-center justify-center gap-1.5 px-3 py-2 text-xs font-medium text-slate-700 bg-slate-100 hover:bg-slate-200 rounded-lg cursor-pointer transition-colors"
              >
                <Upload className="w-3.5 h-3.5" />
                <span>Choose File</span>
              </label>
              <input
                id="sim-file-upload"
                type="file"
                accept=".csv,.txt"
                onChange={handleFileUploadInput}
                className="sr-only"
              />
            </div>
          </div>

          <div>
            <label htmlFor="sim-file-body" className="block text-xs font-medium text-slate-700 mb-1">
              Document Stream Payload (RAM Only)
            </label>
            <textarea
              id="sim-file-body"
              rows={7}
              value={fileContent}
              onChange={(e) => setFileContent(e.target.value)}
              className="w-full px-3 py-2 text-xs font-mono bg-slate-50 border border-slate-200 rounded-lg focus:outline-none focus:ring-2 focus:ring-blue-600"
            />
          </div>

          <div className="flex items-center gap-2">
            <button
              type="button"
              onClick={() => runInMemoryParse(fileContent, filename)}
              className="flex-1 px-4 py-2 text-xs font-semibold text-white bg-blue-600 hover:bg-blue-700 rounded-lg transition-colors whitespace-nowrap"
            >
              Process Stream in Memory
            </button>
            <button
              type="button"
              onClick={() => {
                setLastParse(null);
                clickCallback('file:clear_ram');
              }}
              className="inline-flex items-center gap-1.5 px-3.5 py-2 text-xs font-medium text-slate-700 bg-slate-100 hover:bg-slate-200 rounded-lg transition-colors whitespace-nowrap shrink-0"
            >
              <Trash2 className="w-3.5 h-3.5" />
              <span>Purge RAM</span>
            </button>
          </div>

          {lastParse && (
            <div className="pt-3 border-t border-slate-200 text-xs space-y-2">
              {lastParse.ok ? (
                <div className="flex items-center gap-1.5 text-emerald-700 font-medium">
                  <CheckCircle2 className="w-4 h-4 shrink-0" />
                  <span>Parsed {lastParse.validIds.length} valid unique IDs in memory (0 disk writes)</span>
                </div>
              ) : (
                <div className="flex items-center gap-1.5 text-red-700 font-medium">
                  <ShieldAlert className="w-4 h-4 shrink-0" />
                  <span>Rejected: {lastParse.error}</span>
                </div>
              )}
              <div className="grid grid-cols-2 gap-x-4 gap-y-1 font-mono text-slate-600">
                <span>Bytes Read: {lastParse.byteSize}</span>
                <span>Duplicates: {lastParse.duplicateCount}</span>
                <span>Total Scanned: {lastParse.totalRecords}</span>
                <span>Invalid IDs: {lastParse.invalidCount}</span>
              </div>
            </div>
          )}
        </section>

        {/* Workspace State Summary (Clean flat table, no nested cards) */}
        <section
          aria-label="Workspace State Snapshot"
          className="bg-white border border-slate-200 rounded-xl p-5 space-y-3"
        >
          <h2 className="text-base font-semibold text-slate-900">Workspace State Snapshot</h2>
          <dl className="divide-y divide-slate-100 text-xs">
            <div className="py-2 flex items-center justify-between gap-4">
              <dt className="text-slate-500">MTProto Session</dt>
              <dd className="font-mono text-slate-900">
                {simState.accountLinked ? `${simState.accountLabel} · AES-256-GCM` : 'Disconnected'}
              </dd>
            </div>
            <div className="py-2 flex items-center justify-between gap-4">
              <dt className="text-slate-500">Active Destination</dt>
              <dd className="font-mono text-slate-900">
                {activeChannel ? `${activeChannel.ref} (Admin)` : 'None'}
              </dd>
            </div>
            <div className="py-2 flex items-center justify-between gap-4">
              <dt className="text-slate-500">Ephemeral RAM ID Buffer</dt>
              <dd className="font-mono font-semibold text-blue-700" data-testid="ram-buffer-count">
                {simState.ramIds.length} IDs
              </dd>
            </div>
            <div className="py-2 flex items-center justify-between gap-4">
              <dt className="text-slate-500">Recorded Job Summaries</dt>
              <dd className="font-mono text-slate-900">{simState.jobs.length}</dd>
            </div>
          </dl>
        </section>
      </div>
    </div>
  );
}
