// Dữ liệu mẫu CHỈ dùng khi kiểm thử, ghi vào hồ sơ trình duyệt tạm. Không có trong ứng dụng.
export const seed = p => p.evaluate(async () => {
  const iso = d => new Date(d - new Date().getTimezoneOffset() * 6e4).toISOString().slice(0, 10), day = 864e5, now = Date.now(), Q = {}, rows = { attempts: [], time: [], lessons: [], events: [], cards: [], sessions: [] }
  for (const s of ['ce', 'cn', 'os']) Q[s] = (await (await fetch(`/kb/q-${s}.json`)).json()).filter(q => q.options.length)
  for (let i = 0; i < 12; i++) { if (i === 4) continue; const s = ['ce', 'cn', 'os'][i % 3], n = 8 + (i * 7) % 20; rows.time.push({ id: `${iso(now - i * day)}|${s}|practice`, date: iso(now - i * day), sid: s, kind: 'practice', seconds: 1500 + (i * 977) % 6000 }); for (let k = 0; k < n; k++) { const q = Q[s][i * 25 + k]; rows.attempts.push({ id: `a${i}-${k}`, qid: q.id, sid: s, cid: q.cid, at: now - i * day - k * 1000, score: (k * 7 + i) % 10 < 7 ? 1 : 0, auto: true, ms: 1, mode: 'practice', session: null, answer: ['A'] }) } }
  const at = (h, m = 0) => new Date().setHours(h, m, 0, 0)
  rows.events.push(...[['e1', 'Học lý thuyết: C10', 9, 'ce', 'lesson', true], ['e2', 'Luyện câu hỏi: Mạng', 14, 'cn', 'practice', false], ['e3', 'Ôn Nhật 5', 20, null, 'other', false]].map(([id, title, h, sid, kind, done]) => ({ id, title, start: at(h), end: at(h, 90), sid, cid: null, kind, note: '', done, series: null })))
  rows.lessons.push({ lessonId: 'lesson-is-ch03', sid: 'is', cid: 'is-ch03', status: 'reading', at: now, scroll: .42 }); rows.cards.push(...[1, 2, 3].map(i => ({ id: 'x' + i, sid: 'ce', cid: null, due: now - 1000, interval: 1, ease: 2.5, reps: 1, lapses: 0, at: now })))
  rows.sessions.push({ id: 's1', kind: 'exam', title: 'Đề trộn Mạng máy tính', sids: ['cn'], qids: Q.cn.slice(0, 5).map(q => q.id), startedAt: now - 2 * day, minutes: 20, answers: {}, flags: [], scores: Object.fromEntries(Q.cn.slice(0, 5).map((q, i) => [q.id, i ? 1 : 0])), spent: {}, index: 0, finishedAt: now - 2 * day + 6e5, setId: null })
  await new Promise((ok, no) => { const r = indexedDB.open('examos'); r.onerror = no; r.onsuccess = () => { const t = r.result.transaction(Object.keys(rows), 'readwrite'); for (const k in rows) for (const x of rows[k]) t.objectStore(k).put(x); t.oncomplete = () => { r.result.close(); ok() }; t.onerror = no } })
  return rows.attempts.length
})
