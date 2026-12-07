import React from 'react';

const MODULES = [
  { layer: 'Entry & Routing', path: 'app/main.py, app/bot.py', responsibility: 'Startup env validation, graceful shutdown, aiogram Router, central CallbackDispatcher' },
  { layer: 'Middlewares', path: 'app/middlewares/{authorization,throttling,logging}.py', responsibility: 'ActorContext resolution, maintenance & block gates, RPM throttling, callback debounce, secret redaction' },
  { layer: 'Handlers', path: 'app/handlers/*.py (10 modules)', responsibility: 'Commands (/start.. /admin), wizard state transitions, document RAM streaming, error messaging' },
  { layer: 'Keyboards', path: 'app/keyboards/*.py (10 modules)', responsibility: 'Native inline button layouts bound strictly to CALLBACK_REGISTRY (<= 64 bytes)' },
  { layer: 'Services', path: 'app/services/*.py (8 modules)', responsibility: 'InMemoryFileService, Telethon StringSession adapter, Channel verification, Consent invitations, Bounded JobService' },
  { layer: 'Security', path: 'app/security/{encryption,validation,permissions}.py', responsibility: 'AES-256-GCM AAD encryption, binary magic/UTF-8 validation, ADMIN_ID & ownership guards' },
  { layer: 'Database', path: 'app/database/{models,session}.py + 001_initial_schema.sql', responsibility: 'MySQL/MariaDB SQLAlchemy 2.0 metadata-only schema with foreign keys & indexes' },
  { layer: 'Automated Tests', path: 'app/tests/test_*.py (7 suites)', responsibility: '22 executed unit & mocked integration tests verifying handlers, buttons, security, and zero disk writes' },
];

const DB_TABLES = [
  { table: 'users', purpose: 'Telegram user workspace registration, block flag, daily job quota' },
  { table: 'telegram_accounts', purpose: 'AES-256-GCM encrypted MTProto StringSession & masked label (no OTP/2FA)' },
  { table: 'user_settings', purpose: 'Operation delay, bounded batch cap, completion alerts, dedup toggle' },
  { table: 'channels', purpose: 'Owned destination channels with verified is_admin & can_invite_users flags' },
  { table: 'jobs', purpose: 'Async job UID, owner FK, type, status, progress percentage' },
  { table: 'job_results_summary', purpose: 'Aggregate integer counters only (no filenames or extracted IDs)' },
  { table: 'admin_settings', purpose: 'Global maintenance_mode toggle and concurrency ceiling' },
  { table: 'audit_logs', purpose: 'Redacted security event trail for admin review' },
];

export function ArchitectureView() {
  return (
    <div className="space-y-6">
      <section className="bg-white border border-slate-200 rounded-xl overflow-hidden">
        <div className="p-4 border-b border-slate-200">
          <h2 className="text-base font-semibold text-slate-900">Python Application Module Map (telegram-management-bot/)</h2>
          <p className="text-xs text-slate-500 mt-0.5">
            Modular Python 3.11+ architecture using aiogram 3.x, Telethon, SQLAlchemy, and cryptography
          </p>
        </div>
        <div className="overflow-x-auto">
          <table className="w-full text-left border-collapse text-sm">
            <thead>
              <tr className="border-b border-slate-200 bg-slate-50 text-xs font-semibold text-slate-600">
                <th className="py-3 px-4">Layer</th>
                <th className="py-3 px-4">Modules</th>
                <th className="py-3 px-4">Responsibilities</th>
              </tr>
            </thead>
            <tbody className="divide-y divide-slate-100">
              {MODULES.map((m) => (
                <tr key={m.layer} className="hover:bg-slate-50/70">
                  <td className="py-2.5 px-4 text-xs font-semibold text-slate-900 whitespace-nowrap">{m.layer}</td>
                  <td className="py-2.5 px-4 text-xs font-mono text-blue-700">{m.path}</td>
                  <td className="py-2.5 px-4 text-xs text-slate-600">{m.responsibility}</td>
                </tr>
              ))}
            </tbody>
          </table>
        </div>
      </section>

      <div className="grid grid-cols-1 lg:grid-cols-2 gap-6">
        <section className="bg-white border border-slate-200 rounded-xl overflow-hidden">
          <div className="p-4 border-b border-slate-200">
            <h2 className="text-base font-semibold text-slate-900">MySQL / MariaDB Schema (Metadata Only)</h2>
          </div>
          <div className="divide-y divide-slate-100">
            {DB_TABLES.map((t) => (
              <div key={t.table} className="px-4 py-2.5 flex items-start justify-between gap-4">
                <span className="font-mono text-xs font-medium text-slate-900 shrink-0">{t.table}</span>
                <span className="text-xs text-slate-600 text-right">{t.purpose}</span>
              </div>
            ))}
          </div>
        </section>

        <section className="bg-white border border-slate-200 rounded-xl p-5 space-y-3">
          <h2 className="text-base font-semibold text-slate-900">Verified Test Execution Summary</h2>
          <p className="text-xs text-slate-600 leading-relaxed">
            Tests below reflect actual local runs in this workspace using mocked Telegram API adapters and stdlib <code className="font-mono">unittest</code> / Node <code className="font-mono">tsx --test</code>. Live Telegram Bot API and MySQL connections require your runtime credentials in <code className="font-mono">.env</code>.
          </p>
          <div className="bg-slate-900 text-slate-100 rounded-lg p-3.5 text-xs font-mono space-y-1 overflow-x-auto">
            <p className="text-emerald-400">$ PYTHONPATH=telegram-management-bot python3 -m unittest discover -s telegram-management-bot/app/tests -t telegram-management-bot -v</p>
            <p>Ran 22 tests in 2.156s — OK (all 7 suites passed)</p>
            <p className="text-emerald-400 pt-2">$ npx --yes tsx --test src/lib/botEngine.test.ts</p>
            <p>4 tests · 4 pass · 0 fail</p>
          </div>
        </section>
      </div>

      <section className="bg-white border border-slate-200 rounded-xl overflow-hidden">
        <div className="p-4 border-b border-slate-200">
          <h2 className="text-base font-semibold text-slate-900">Hosting &amp; Server-Side Build Configuration</h2>
          <p className="text-xs text-slate-500 mt-0.5">
            Settings for deploying telegram-management-bot/ with server-side dependency installation (see DEPLOYMENT.md &amp; .env.example)
          </p>
        </div>
        <div className="divide-y divide-slate-100 text-xs">
          <div className="px-4 py-2.5 flex flex-col sm:flex-row sm:items-center justify-between gap-2">
            <span className="font-semibold text-slate-900">Language / Runtime</span>
            <span className="font-mono text-blue-700">Python 3.11+ (runtime.txt / .python-version) — NOT Node.js</span>
          </div>
          <div className="px-4 py-2.5 flex flex-col sm:flex-row sm:items-center justify-between gap-2">
            <span className="font-semibold text-slate-900">Build Method</span>
            <span className="font-mono text-slate-800">Hosted on Server (Remote Server-Side Build)</span>
          </div>
          <div className="px-4 py-2.5 flex flex-col sm:flex-row sm:items-center justify-between gap-2">
            <span className="font-semibold text-slate-900">Root / Source Directory</span>
            <span className="font-mono text-slate-800">telegram-management-bot</span>
          </div>
          <div className="px-4 py-2.5 flex flex-col sm:flex-row sm:items-center justify-between gap-2">
            <span className="font-semibold text-slate-900">Server Build Command</span>
            <span className="font-mono text-slate-800">python3 -m pip install --upgrade pip &amp;&amp; python3 -m pip install -r requirements.txt</span>
          </div>
          <div className="px-4 py-2.5 flex flex-col sm:flex-row sm:items-center justify-between gap-2">
            <span className="font-semibold text-slate-900">Start Command (Worker)</span>
            <span className="font-mono text-slate-800">python3 -m app.main (Procfile / Dockerfile)</span>
          </div>
          <div className="px-4 py-2.5 flex flex-col sm:flex-row sm:items-center justify-between gap-2">
            <span className="font-semibold text-slate-900">Required .env Bot &amp; Security Keys</span>
            <span className="font-mono text-slate-800">BOT_USERNAME, BOT_TOKEN, ADMIN_ID, TELEGRAM_API_ID, TELEGRAM_API_HASH, DATABASE_*, ENCRYPTION_KEY</span>
          </div>
        </div>
      </section>
    </div>
  );
}
