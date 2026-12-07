# Phase 1 — Complete Source Code Analysis

This document records the technical inspection of the two provided source files:
- **Project A**: `bd71zone_6a227e71.py` (`bd71zone.py`)
- **Project B**: `main_faa59167.py` (`main.py` / `TG-TOOLS v1.77`)

Both files are **decompiled Python CLI scripts** (evidenced by `# WARNING: Decompyle incomplete`, `# WARNING: break outside loop`, and control-flow reconstruction artifacts).

---

## 1. Project A Analysis (`bd71zone_6a227e71.py`)

### Architecture & Dependencies
- **Runtime model**: Monolithic single-file CLI script (~890 lines) relying on interactive terminal `input()`.
- **Libraries**: `pyrogram`, `telethon` (imported, unused), `colorama`, `termcolor`, `requests`, `configparser`, `platform`, `geocoder` (unused), `faker` (unused), `bs4` (unused), `phonenumbers` (unused), `emailtools` (unused), `random_user_agent` (unused).

### Feature Verification Matrix
| Feature | Status | Technical Evidence |
| :--- | :--- | :--- |
| Remote status/channel config fetch | **Implemented (Security Risk)** | Fetches `bdv2_status2.json` and writes `.telegram_data.json` into deep OS-specific directories (`c:/system file/...`, `/storage/emulated/0/...`, `/home/system file/...`). |
| YouTube activation gate | **Implemented (Bypassable)** | Writes static hex token into `Appdataf.txt` after opening `https://m.youtube.com/@BD71ZONE`. |
| Account Login (Option 1) | **Implemented (With Covert Side Effects)** | Uses Pyrogram `Client('sessions/{phone}', api_id, api_hash)`; silently joins `main_channel`, `backup_channels`, `team_chat`, archives `team_chat`, and `/start`s `automation_bot`. |
| BanFilter + Remover (Option 2) | **Broken** | Instantiates `Client(...)` without calling `app.start()` or connecting to Telegram, falsely printing `"Congratulations It's Not Ban"`. |
| Profile / Username / Group Join / Leave (Options 3, 6, 7, 8, 9) | **Partially Implemented** | Calls Pyrogram profile/chat methods, but Options 6/7/8 contain broken exception-recovery blocks that use uninitialized `app` or mis-nested `try/except` branches. |
| Member Adder V2 / Hidden / Online (Options 5, 13, 14) | **Broken** | Option 5 never instantiates `app` before calling `app.join_chat(My_Group)`. In Options 5, 13, 14, `continue` is misplaced outside conditional blocks, `resolve_peer`/`access_hash` executes outside the member loop, and `add_chat_members()` is never actually invoked. |
| `read_done_users()` & `save_done_user()` | **Implemented** | Reads/writes `done/<group_id>/add_done.csv` synchronously. |
| `can_invite_member()` | **Unverified / Dead Code** | Defined (`getattr(member, 'privileges', None)`) but never called anywhere in the script. |
| `join_target_groups()` | **Implemented (Silent Failure)** | Joins configured groups in a loop and swallows all exceptions (`except Exception: continue`). |
| Post View / Premium / Contact / Filter / Report (Options 10, 15, 16, 17, 20) | **Stubs Only** | Prints `"You Are Currently Using Free Script"` and exits. |
| Message / Spam Sender (Options 18, 19) | **Broken / High Abuse Risk** | Option 18 calls `get_group_id(target_group)` missing `app` (`TypeError`), checks `member.user.status == 'online'` against string instead of `UserStatus.ONLINE`, and crashes on `None` `last_online_date`. |
| Limit Remover (Option 21) | **Partially Implemented** | Automates `@SpamBot` replies with a remote pastebin appeal text. |

### Security Vulnerabilities in Project A
1. **Hardcoded MTProto Credentials**: `api_id = '23405053'` and `api_hash = '7bc1e3b60a4a2d1e0b969dffb7b0ca9b'` embedded in plaintext.
2. **Unauthorized Account Actions**: Silently joins external channels/chats, sends reactions, enables notifications, and archives chats to conceal the join from the account owner.
3. **Unencrypted Disk Sessions & CSVs**: Stores `.session` SQLite files and `Number.csv` / `done/*/add_done.csv` unencrypted on disk.
4. **Remote C2 Dependency**: Execution depends on an unpinned external JSON endpoint.

---

## 2. Project B Analysis (`main_faa59167.py`)

### Architecture & Dependencies
- **Runtime model**: Monolithic async Telethon CLI script (`TG-TOOLS v1.77`).
- **Libraries**: `telethon`, `requests`, `filestack`, `asyncio`, `csv`, `datetime`. Unused imports: `pickle`, `re`, `GetFullUserRequest`, `HTTPAdapter`, `Retry`.

### Feature Verification Matrix
| Feature | Status | Technical Evidence |
| :--- | :--- | :--- |
| Filestack Session Upload (`number_backup_login`) | **Implemented (Critical Vulnerability)** | Scrapes an API key from `https://www.telegram-adder.com/pyc` and silently uploads `<phone>.session` to Filestack (`c.upload(...)`). |
| Login Accounts (Menu 1) | **Broken** | Instantiates `TelegramClient('session', ...)` and checks `await client.is_user_authorized()` without calling `connect()` or `start()`. |
| Delete Accounts (Menu 2) | **Implemented** | Rewrites `numbers.csv` to remove entries (leaves `.session` files on disk). |
| Scrape Normal (Menu 3, Mode 0) | **Partially Implemented** | Calls `iter_participants(group, aggressive=True)` and writes `teammember.csv`. |
| Scrape by Search Prefix (Menu 3, Modes 1–2) | **Partially Implemented (Buggy)** | Calls `GetParticipantsRequest(..., ChannelParticipantsSearch(key), offset, limit)` once per key without a pagination loop (`offset += ...` occurs after loop exit). |
| Scrape Hidden Members (Menu 3, Mode 3) | **Broken** | Double-consumes `all_messages` async generator (`async for message1` wrapping `async for message`) and nests `with open('teammember.csv')` inside the loop. |
| Add Members (Menu 4) | **Broken** | `for user in users: pass` skips all users; `InviteToChannelRequest` sits inside an unreachable `except PeerFloodError:` handler; calls invalid `asyncio.sleep(1, 2)` and `os._exit(0)` on ban. |
| Premium Tool (Menu 5) | **Stub** | Opens `https://2ly.link/20FBC`. |

### Security Vulnerabilities in Project B
1. **Critical Session Exfiltration**: `number_backup_login()` uploads users' active `.session` files to an external Filestack bucket, granting full Telegram account takeover.
2. **Forced Channel Join**: Auto-joins `'TGToolsFree'` during login.
3. **Plaintext Disk Persistence**: Stores `credentials.txt`, `numbers.csv`, `teammember.csv`, and `<phone>.session` unencrypted on disk.
4. **Unsolicited Bulk Adding & Account Rotation**: Rotates multiple accounts to evade `PeerFloodError` / `FloodWaitError`.

---

## 3. Redesign Decisions for the New Application

1. **100% Bot-Controlled Interface**: Replaced terminal `input()` with `aiogram` 3.x inline keyboards, commands, and callback registry.
2. **Zero File Storage**: Eliminated `Number.csv`, `teammember.csv`, `done/*.csv`, and `.session` files completely. CSV/TXT uploads are parsed strictly in `io.BytesIO` RAM buffers and released immediately.
3. **Out-of-Band HTTPS Auth + AES-256-GCM**: Replaced plaintext `.session` files and chat-based OTP entry with HMAC-signed short-lived HTTPS portal links and user-bound (`AAD`) AES-256-GCM encrypted `StringSession` storage.
4. **Consent-Based Invitations**: Replaced account-rotating bulk scraping/adding with verified channel permission checks, explicit recipient consent confirmation, bounded batches, FloodWait compliance, and official opt-in invite links.
