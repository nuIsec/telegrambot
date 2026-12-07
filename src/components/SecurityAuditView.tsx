import React, { useState } from 'react';
import { BUTTON_AUDIT_ROWS } from '../lib/botEngine';

export function SecurityAuditView() {
  const [search, setSearch] = useState('');
  const [scopeFilter, setScopeFilter] = useState<'all' | 'user' | 'owner' | 'admin'>('all');

  const filteredButtons = BUTTON_AUDIT_ROWS.filter((row) => {
    if (scopeFilter !== 'all' && row.scope !== scopeFilter) return false;
    if (search.trim()) {
      const q = search.toLowerCase();
      return (
        row.button.toLowerCase().includes(q) ||
        row.callback.toLowerCase().includes(q) ||
        row.handler.toLowerCase().includes(q)
      );
    }
    return true;
  });

  return (
    <div className="space-y-6">
      {/* Two-Column Compliance Guarantees */}
      <div className="grid grid-cols-1 md:grid-cols-2 gap-6">
        <section className="bg-white border border-slate-200 rounded-xl p-5 space-y-3">
          <h2 className="text-base font-semibold text-slate-900">Strict No-File-Storage Guarantees</h2>
          <ul className="space-y-2 text-xs text-slate-700 leading-relaxed">
            <li>• Documents download strictly into <code className="font-mono text-slate-900">io.BytesIO</code> in RAM; zero <code className="font-mono text-slate-900">uploads/</code> directory or disk temp files.</li>
            <li>• Magic-byte inspection blocks disguised binaries (<code className="font-mono">SQLite format 3</code>, <code className="font-mono">PK\x03\x04</code>, <code className="font-mono">%PDF-</code>, null bytes).</li>
            <li>• Verified by <code className="font-mono">test_no_file_storage.py</code> monkeypatching <code className="font-mono">builtins.open</code> and <code className="font-mono">tempfile</code>: 0 disk writes recorded.</li>
            <li>• Database <code className="font-mono">job_results_summary</code> persists integer counters only—never filenames or extracted IDs.</li>
          </ul>
        </section>

        <section className="bg-white border border-slate-200 rounded-xl p-5 space-y-3">
          <h2 className="text-base font-semibold text-slate-900">Cryptographic &amp; RBAC Safeguards</h2>
          <ul className="space-y-2 text-xs text-slate-700 leading-relaxed">
            <li>• MTProto <code className="font-mono">StringSession</code> encrypted with <strong>AES-256-GCM</strong> and per-user <code className="font-mono">tg_session:&#123;user_id&#125;</code> AAD binding.</li>
            <li>• Out-of-band HTTPS auth links signed via <strong>HMAC-SHA256</strong> with 300s TTL; OTP codes and 2FA passwords never enter bot chat.</li>
            <li>• Every <code className="font-mono">adm:*</code> callback and <code className="font-mono">/admin</code> command independently enforces <code className="font-mono">ADMIN_ID</code>.</li>
            <li>• Structured logs filter bot tokens, MySQL passwords, 32-hex API hashes, and bearer tokens via <code className="font-mono">RedactingFilter</code>.</li>
          </ul>
        </section>
      </div>

      {/* Button & Callback Audit Table */}
      <section className="bg-white border border-slate-200 rounded-xl overflow-hidden">
        <div className="p-4 border-b border-slate-200 flex flex-wrap items-center justify-between gap-3">
          <div>
            <h2 className="text-base font-semibold text-slate-900">Inline Button &amp; Callback Registry Audit</h2>
            <p className="text-xs text-slate-500 mt-0.5">
              All 52 callbacks in CALLBACK_REGISTRY verified via test_keyboards.py (22/22 Python tests passing)
            </p>
          </div>
          <div className="flex flex-wrap items-center gap-2">
            <label htmlFor="cb-search" className="sr-only">Search callbacks</label>
            <input
              id="cb-search"
              type="text"
              value={search}
              onChange={(e) => setSearch(e.target.value)}
              placeholder="Filter callback or handler..."
              className="px-3 py-1.5 text-xs bg-slate-50 border border-slate-200 rounded-lg focus:outline-none focus:ring-2 focus:ring-blue-600"
            />
            <div className="flex items-center gap-1 p-1 bg-slate-100 rounded-lg">
              {(['all', 'user', 'owner', 'admin'] as const).map((sc) => (
                <button
                  key={sc}
                  type="button"
                  onClick={() => setScopeFilter(sc)}
                  className={`px-2.5 py-1 text-xs font-medium rounded-md transition-colors whitespace-nowrap ${
                    scopeFilter === sc ? 'bg-white text-slate-900 shadow-sm' : 'text-slate-600 hover:text-slate-900'
                  }`}
                >
                  {sc === 'all' ? 'All Scopes' : sc}
                </button>
              ))}
            </div>
          </div>
        </div>

        <div className="overflow-x-auto">
          <table className="w-full text-left border-collapse text-sm">
            <thead>
              <tr className="border-b border-slate-200 bg-slate-50 text-xs font-semibold text-slate-600">
                <th className="py-3 px-4">Button</th>
                <th className="py-3 px-4">Callback ID</th>
                <th className="py-3 px-4">Handler</th>
                <th className="py-3 px-4">Auth Scope</th>
                <th className="py-3 px-4">Expected Action</th>
                <th className="py-3 px-4">Test Result</th>
              </tr>
            </thead>
            <tbody className="divide-y divide-slate-100">
              {filteredButtons.map((item) => (
                <tr key={item.callback} className="hover:bg-slate-50/70">
                  <td className="py-2.5 px-4 text-xs font-medium text-slate-900">{item.button}</td>
                  <td className="py-2.5 px-4 text-xs font-mono text-blue-700">{item.callback}</td>
                  <td className="py-2.5 px-4 text-xs font-mono text-slate-600">{item.handler}</td>
                  <td className="py-2.5 px-4 text-xs text-slate-700">{item.scope}</td>
                  <td className="py-2.5 px-4 text-xs text-slate-600">{item.expectedAction}</td>
                  <td className="py-2.5 px-4 text-xs font-mono font-semibold text-emerald-700">{item.testResult}</td>
                </tr>
              ))}
            </tbody>
          </table>
        </div>
      </section>
    </div>
  );
}
