/**
 * @license
 * SPDX-License-Identifier: Apache-2.0
 */

import React, { useState } from 'react';
import { BotSimulatorView } from './components/BotSimulatorView';
import { SourceAuditView } from './components/SourceAuditView';
import { SecurityAuditView } from './components/SecurityAuditView';
import { ArchitectureView } from './components/ArchitectureView';
import { BotSimState, createInitialSimState } from './lib/botEngine';

type ActiveTab = 'simulator' | 'source' | 'security' | 'architecture';

export default function App() {
  const [activeTab, setActiveTab] = useState<ActiveTab>('simulator');
  const [simState, setSimState] = useState<BotSimState>(() => createInitialSimState('admin'));

  const toggleRole = () => {
    setSimState((prev) => ({
      ...prev,
      role: prev.role === 'admin' ? 'user' : 'admin',
    }));
  };

  return (
    <div className="min-h-screen bg-slate-50 text-slate-900 flex flex-col">
      {/* Strict 3-zone Top Bar Contract */}
      <header className="bg-white border-b border-slate-200 px-4 sm:px-6 py-3.5 flex items-center justify-between gap-3 sm:gap-8">
        <a
          href="#simulator"
          onClick={(e) => {
            e.preventDefault();
            setActiveTab('simulator');
          }}
          className="text-sm sm:text-base font-bold tracking-tight text-slate-900 whitespace-nowrap shrink-0"
        >
          TG Control Workbench
        </a>

        <nav aria-label="Primary sections" className="flex items-center gap-4 sm:gap-6 overflow-x-auto min-w-0">
          {(
            [
              ['simulator', 'Bot Simulator'],
              ['source', 'Source Audit'],
              ['security', 'Security & Audits'],
              ['architecture', 'Architecture'],
            ] as const
          ).map(([id, label]) => (
            <button
              key={id}
              type="button"
              onClick={() => setActiveTab(id)}
              className={`text-xs sm:text-sm font-medium pb-0.5 border-b-2 transition-colors whitespace-nowrap shrink-0 ${
                activeTab === id
                  ? 'border-blue-600 text-slate-900'
                  : 'border-transparent text-slate-600 hover:text-slate-900'
              }`}
            >
              {label}
            </button>
          ))}
        </nav>

        <div className="shrink-0">
          <button
            type="button"
            onClick={toggleRole}
            className="px-3 sm:px-3.5 py-1.5 sm:py-2 text-xs font-semibold text-white bg-slate-900 hover:bg-slate-800 rounded-lg transition-colors whitespace-nowrap shrink-0"
          >
            {simState.role === 'admin' ? 'Role: Admin' : 'Role: User'}
          </button>
        </div>
      </header>

      <main className="flex-1 max-w-7xl w-full mx-auto px-4 sm:px-6 py-6">
        {activeTab === 'simulator' && (
          <BotSimulatorView simState={simState} setSimState={setSimState} />
        )}
        {activeTab === 'source' && <SourceAuditView />}
        {activeTab === 'security' && <SecurityAuditView />}
        {activeTab === 'architecture' && <ArchitectureView />}
      </main>
    </div>
  );
}
