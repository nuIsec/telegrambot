import React, { useState } from 'react';
import { SOURCE_AUDIT_FINDINGS, SourceAuditRow } from '../lib/botEngine';

export function SourceAuditView() {
  const [projectFilter, setProjectFilter] = useState<'all' | 'bd71zone.py' | 'main.py'>('all');
  const [statusFilter, setStatusFilter] = useState<'all' | SourceAuditRow['status']>('all');

  const filtered = SOURCE_AUDIT_FINDINGS.filter((row) => {
    if (projectFilter !== 'all' && row.project !== projectFilter) return false;
    if (statusFilter !== 'all' && row.status !== statusFilter) return false;
    return true;
  });

  const brokenCount = SOURCE_AUDIT_FINDINGS.filter((r) => r.status === 'Broken').length;
  const deadCount = SOURCE_AUDIT_FINDINGS.filter((r) => r.status === 'Unverified / Dead').length;

  return (
    <div className="space-y-6">
      {/* Summary Strip */}
      <div className="grid grid-cols-2 md:grid-cols-4 gap-4">
        <div className="bg-white border border-slate-200 rounded-xl p-4">
          <p className="text-xs text-slate-500">Audited Findings</p>
          <p className="text-2xl font-semibold font-mono text-slate-900 mt-1">{SOURCE_AUDIT_FINDINGS.length}</p>
        </div>
        <div className="bg-white border border-slate-200 rounded-xl p-4">
          <p className="text-xs text-slate-500">Broken Features</p>
          <p className="text-2xl font-semibold font-mono text-red-700 mt-1">{brokenCount}</p>
        </div>
        <div className="bg-white border border-slate-200 rounded-xl p-4">
          <p className="text-xs text-slate-500">Dead / Unverified Code</p>
          <p className="text-2xl font-semibold font-mono text-amber-700 mt-1">{deadCount}</p>
        </div>
        <div className="bg-white border border-slate-200 rounded-xl p-4">
          <p className="text-xs text-slate-500">Critical Security Risks</p>
          <p className="text-2xl font-semibold font-mono text-slate-900 mt-1">3</p>
        </div>
      </div>

      {/* Filter Toolbar */}
      <div className="bg-white border border-slate-200 rounded-xl overflow-hidden">
        <div className="p-4 border-b border-slate-200 flex flex-wrap items-center justify-between gap-3">
          <div>
            <h2 className="text-base font-semibold text-slate-900">Phase 1 Source Code Audit</h2>
            <p className="text-xs text-slate-500 mt-0.5">
              Comparative technical inspection of bd71zone_6a227e71.py and main_faa59167.py
            </p>
          </div>
          <div className="flex flex-wrap items-center gap-2">
            <div className="flex items-center gap-1 p-1 bg-slate-100 rounded-lg">
              {(['all', 'bd71zone.py', 'main.py'] as const).map((proj) => (
                <button
                  key={proj}
                  type="button"
                  onClick={() => setProjectFilter(proj)}
                  className={`px-3 py-1 text-xs font-medium rounded-md transition-colors whitespace-nowrap ${
                    projectFilter === proj
                      ? 'bg-white text-slate-900 shadow-sm'
                      : 'text-slate-600 hover:text-slate-900'
                  }`}
                >
                  {proj === 'all' ? 'All Files' : proj}
                </button>
              ))}
            </div>
            <label htmlFor="status-filter" className="sr-only">Filter by status</label>
            <select
              id="status-filter"
              value={statusFilter}
              onChange={(e) => setStatusFilter(e.target.value as 'all' | SourceAuditRow['status'])}
              className="px-3 py-1.5 text-xs bg-slate-50 border border-slate-200 rounded-lg text-slate-700"
            >
              <option value="all">All Statuses</option>
              <option value="Broken">Broken</option>
              <option value="Implemented">Implemented (Risky)</option>
              <option value="Unverified / Dead">Unverified / Dead</option>
            </select>
          </div>
        </div>

        <div className="overflow-x-auto">
          <table className="w-full text-left border-collapse text-sm">
            <thead>
              <tr className="border-b border-slate-200 bg-slate-50 text-xs font-semibold text-slate-600">
                <th className="py-3 px-4">Source File</th>
                <th className="py-3 px-4">Feature / Function</th>
                <th className="py-3 px-4">Verification Status</th>
                <th className="py-3 px-4">Technical Finding</th>
                <th className="py-3 px-4">New Bot Redesign</th>
              </tr>
            </thead>
            <tbody className="divide-y divide-slate-100">
              {filtered.map((row, idx) => (
                <tr key={idx} className="hover:bg-slate-50/70 align-top">
                  <td className="py-3 px-4 font-mono text-xs text-slate-700 whitespace-nowrap">{row.project}</td>
                  <td className="py-3 px-4 font-medium text-slate-900 text-xs">{row.feature}</td>
                  <td className="py-3 px-4 text-xs whitespace-nowrap font-medium">
                    <span
                      className={
                        row.status === 'Broken'
                          ? 'text-red-700'
                          : row.status === 'Unverified / Dead'
                            ? 'text-amber-700'
                            : 'text-slate-700'
                      }
                    >
                      {row.status}
                    </span>
                  </td>
                  <td className="py-3 px-4 text-xs text-slate-600 leading-relaxed">{row.finding}</td>
                  <td className="py-3 px-4 text-xs text-slate-700 leading-relaxed">{row.redesign}</td>
                </tr>
              ))}
            </tbody>
          </table>
        </div>
      </div>
    </div>
  );
}
