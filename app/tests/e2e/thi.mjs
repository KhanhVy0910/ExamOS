const Q = async (U, s) => new Map((await (await fetch(`${U}/kb/q-${s}.json`)).json()).map(q => [q.id, q]))
export default {
  async 'thi-de-tron'({ p, U, assert, idb }) {
    await p.goto(U + '/thi?mon=os'); await p.getByRole('button', { name: 'Tạo đề trộn' }).click(); await p.getByLabel('Số câu').fill('6'); await p.getByText('Xem đáp án ngay từng câu', { exact: true }).click(); await p.getByText(/^Thi như thật:/).waitFor(); await p.getByRole('button', { name: 'Bắt đầu thi' }).click()
    await p.getByRole('timer').waitFor(); const s = (await idb('sessions'))[0], m = await Q(U, 'os'); assert.equal(s.qids.length, 6)
    for (let i = 0; i < 4; i++) { const q = m.get(s.qids[i]); await p.getByText(`Câu ${i + 1}`, { exact: true }).first().waitFor(); const ks = q.any ? q.answer.slice(0, 1) : q.answer; for (const k of ks) await p.keyboard.press(String(q.options.findIndex(o => o.key === k) + 1)); if (i === 1) { await p.waitForTimeout(150); await p.reload(); await p.getByRole('timer').waitFor(); await p.getByText('Đã làm 2/6').waitFor() } await p.getByRole('button', { name: 'Câu tiếp' }).click() }
    await p.getByRole('button', { name: 'Nộp bài' }).first().click(); await p.getByText(/Còn 2 câu chưa làm/).waitFor(); await p.getByRole('dialog').getByRole('button', { name: 'Nộp bài' }).click()
    assert.equal(await p.getByTestId('score').innerText(), '6,7'); await p.getByText('Bỏ trống 2').click(); assert.equal((await idb('attempts')).length, 4)
  },
  async 'het-gio-tu-nop'({ p, U, assert, idb }) {
    await p.goto(U + '/thi?mon=is'); await p.getByRole('button', { name: 'Tạo đề trộn' }).click(); await p.getByLabel('Số câu').fill('3'); await p.getByText('Xem đáp án ngay từng câu', { exact: true }).click(); await p.getByText(/^Thi như thật:/).waitFor(); await p.getByRole('button', { name: 'Bắt đầu thi' }).click(); await p.getByRole('timer').waitFor()
    await p.evaluate(() => new Promise(ok => { const r = indexedDB.open('examos'); r.onsuccess = () => { const t = r.result.transaction('sessions', 'readwrite'), o = t.objectStore('sessions'), g = o.getAll(); g.onsuccess = () => { const s = g.result[0]; s.startedAt -= s.minutes * 60000 - 2500; o.put(s) }; t.oncomplete = () => { r.result.close(); ok() } } }))
    await p.reload(); await p.getByTestId('score').waitFor(); const s = (await idb('sessions'))[0]; assert.equal(s.finishedAt, s.startedAt + s.minutes * 60000)
  },
  async 'thi-tu-luan'({ p, U, assert }) {
    await p.goto(U + '/thi?mon=is'); await p.getByRole('button', { name: /Cuối kỳ 20221/ }).click(); await p.getByText('Xem đáp án ngay từng câu', { exact: true }).click(); await p.getByText(/^Thi như thật:/).waitFor(); await p.getByRole('button', { name: 'Bắt đầu thi' }).click()
    await p.getByRole('textbox').fill('Eve phát lại thông điệp 3'); await p.getByRole('button', { name: 'Nộp bài' }).first().click(); await p.getByRole('dialog').getByRole('button', { name: 'Nộp bài' }).click()
    await p.getByText('1 câu đang chờ bạn tự chấm').waitFor(); await p.getByRole('button', { name: /^1/ }).click(); await p.getByRole('button', { name: 'Đúng', exact: true }).click(); await p.waitForTimeout(300); assert.equal(await p.getByTestId('score').innerText(), '3,3')
  },
  async 'thi-xem-dap-an'({ p, U, assert, idb }) {
    await p.goto(U + '/thi?mon=is'); await p.getByRole('button', { name: /Cuối kỳ 20241/ }).click(); await p.getByRole('button', { name: 'Bắt đầu thi' }).click(); await p.getByRole('timer').waitFor()
    const s = (await idb('sessions'))[0], m = await Q(U, 'is'), L = s.qids.map(i => m.get(i)), go = async f => { const i = L.findIndex(f); await p.getByRole('button', { name: new RegExp(`^Câu ${i + 1},`) }).first().click(); return L[i] }, many = q => q.type === 'multi_select' && !q.any
    const a = await go(q => q.options.length && q.answer.length && !many(q)), pick = k => p.getByRole('radio').nth(a.options.findIndex(o => o.key === k))
    await pick(a.options.find(o => !a.answer.includes(o.key)).key).click(); await p.getByText(/Chưa đúng\. Đáp án/).waitFor(); await p.getByRole('heading', { name: 'Lời giải' }).first().waitFor()
    await pick(a.answer[0]).click({ force: true }); await p.waitForTimeout(150); assert.notDeepEqual((await idb('sessions'))[0].answers[a.id], [a.answer[0]], 'đã xem đáp án thì khóa')
    const e = await go(q => !q.options.length); await p.getByRole('textbox').fill('bài làm'); await p.getByRole('button', { name: 'Xem đáp án' }).click(); await p.getByRole('button', { name: 'Đúng một phần' }).click(); await p.waitForTimeout(200)
    if (L.some(many)) { const x = await go(many); for (const k of x.answer) await p.getByRole('checkbox').nth(x.options.findIndex(o => o.key === k)).click(); assert.equal(await p.getByRole('status').count(), 0); await p.getByRole('button', { name: 'Xem đáp án' }).click(); await p.getByRole('status').filter({ hasText: /^Đúng$/ }).waitFor() }
    await go(q => q.id === a.id)
    await p.reload(); await p.getByRole('timer').waitFor(); await go(q => q.id === a.id); await p.getByText(/Chưa đúng\. Đáp án/).waitFor()
    await p.getByRole('button', { name: 'Nộp bài' }).first().click(); await p.getByRole('dialog').getByRole('button', { name: 'Nộp bài' }).click(); await p.getByTestId('score').waitFor()
    const z = (await idb('sessions'))[0]; assert.equal(z.scores[a.id], 0); assert.equal(z.scores[e.id], .5); assert.equal((await idb('attempts')).find(x => x.qid === e.id).score, .5)
  },
  async 'luyen-chon-la-hien'({ p, U }) {
    await p.goto(U + '/luyen?mon=os&chuong=os-ch01'); await p.getByRole('button', { name: 'Một đáp án', exact: true }).first().click(); await p.getByRole('button', { name: 'Bắt đầu luyện' }).click(); await p.getByRole('radio').first().click(); await p.getByRole('status').waitFor()
    await p.goto(U + '/luyen?mon=os&chuong=os-ch01'); await p.getByText('Chọn là hiện đáp án ngay').click(); await p.getByRole('button', { name: 'Một đáp án', exact: true }).first().click(); await p.getByRole('button', { name: 'Bắt đầu luyện' }).click(); await p.getByRole('radio').first().click(); await p.waitForTimeout(400); if (await p.getByRole('status').count()) throw new Error('tắt rồi mà vẫn hiện'); await p.getByRole('button', { name: 'Kiểm tra' }).click(); await p.getByRole('status').waitFor()
  },
}
