import test from 'node:test';
import assert from 'node:assert/strict';
import { createInitialSimState, handleBotAction, parseInMemoryIds } from './botEngine';

test('parseInMemoryIds parses CSV with header, deduplicates, and rejects invalid IDs', () => {
  const csv = 'username,user_id\nalice,100001\nbob,100002\ndup,100001\nbad,xyz\n';
  const result = parseInMemoryIds(csv, 'members.csv');
  assert.equal(result.ok, true);
  assert.equal(result.extension, '.csv');
  assert.deepEqual(result.validIds, [100001, 100002]);
  assert.equal(result.duplicateCount, 1);
  assert.equal(result.invalidCount, 1);
});

test('parseInMemoryIds rejects non-csv/txt extensions and SQLite binary files', () => {
  const exeRes = parseInMemoryIds('100001', 'payload.exe');
  assert.equal(exeRes.ok, false);

  const sqliteRes = parseInMemoryIds('SQLite format 3\x00abc', 'session.csv');
  assert.equal(sqliteRes.ok, false);
});

test('handleBotAction enforces ADMIN_ID guard on admin panel when switched to user role', () => {
  const userState = createInitialSimState('user');
  const next = handleBotAction(userState, 'menu:admin', false);
  const last = next.messages[next.messages.length - 1];
  assert.match(last.title ?? '', /Access Denied/i);
});

test('handleBotAction purges RAM buffer after launching consented invitation job', () => {
  let state = createInitialSimState('admin');
  state.ramIds = [500001, 500002, 500003];
  state.ramSource = 'In-memory CSV';
  state = handleBotAction(state, 'inv:confirm_consent', false);
  assert.equal(state.ramIds.length, 0);
  assert.equal(state.jobs[0].type, 'invitation');
  assert.equal(state.jobs[0].validCount, 3);
});
