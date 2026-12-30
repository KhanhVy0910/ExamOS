const Q = async (U, s) => new Map((await (await fetch(`${U}/kb/q-${s}.json`)).json()).map(q => [q.id, q]))
export default {
  async 'thi-de-tron'({ p, U, assert, idb }) {
    await p.goto(U + '/thi?mon=os'); await p.getByRole('button', { name: 'Tạo đề trộn' }).click(); await p.getByLabel('Số câu').fill('6'); await p.getByRole('button', { name: 'Bắt đầu thi' }).click()
    await p.getByRole('timer').waitFor(); const s = (await idb('sessions'))[0], m = await Q(U, 'os'); assert.equal(s.qids.length, 6)
    for (let i = 0; i < 4; i++) { const q = m.get(s.qids[i]); await p.getByText(`Câu ${i + 1}`, { exact: true }).first().waitFor(); const ks = q.any ? q.answer.slice(0, 1) : q.answer; for (const k of ks) await p.keyboard.press(String(q.options.findIndex(o => o.key === k) + 1)); if (i === 1) { await p.waitForTimeout(150); await p.reload(); await p.getByRole('timer').waitFor(); await p.getByText('Đã làm 2/6').waitFor() } await p.getByRole('button', { name: 'Câu tiếp' }).click() }
    await p.getByRole('button', { name: 'Nộp bài' }).first().click(); await p.getByText(/Còn 2 câu chưa làm/).waitFor(); await p.getByRole('dialog').getByRole('button', { name: 'Nộp bài' }).click()
    assert.equal(await p.getByTestId('score').innerText(), '6,7'); await p.getByText('Bỏ trống 2').click(); assert.equal((await idb('attempts')).length, 4)
  },
  async 'het-gio-tu-nop'({ p, U, assert, idb }) {
    await p.goto(U + '/thi?mon=is'); await p.getByRole('button', { name: 'Tạo đề trộn' }).click(); await p.getByLabel('Số câu').fill('3'); await p.getByRole('button', { name: 'Bắt đầu thi' }).click(); await p.getByRole('timer').waitFor()
    await p.evaluate(() => new Promise(ok => { const r = indexedDB.open('examos'); r.onsuccess = () => { const t = r.result.transaction('sessions', 'readwrite'), o = t.objectStore('sessions'), g = o.getAll(); g.onsuccess = () => { const s = g.result[0]; s.startedAt -= s.minutes * 60000 - 2500; o.put(s) }; t.oncomplete = () => { r.result.close(); ok() } } }))
    await p.reload(); await p.getByTestId('score').waitFor(); const s = (await idb('sessions'))[0]; assert.equal(s.finishedAt, s.startedAt + s.minutes * 60000)
  },
  async 'thi-tu-luan'({ p, U, assert }) {
    await p.goto(U + '/thi?mon=is'); await p.getByRole('button', { name: /Cuối kỳ 20221/ }).click(); await p.getByRole('button', { name: 'Bắt đầu thi' }).click()
    await p.getByRole('textbox').fill('Eve phát lại thông điệp 3'); await p.getByRole('button', { name: 'Nộp bài' }).first().click(); await p.getByRole('dialog').getByRole('button', { name: 'Nộp bài' }).click()
    await p.getByText('1 câu đang chờ bạn tự chấm').waitFor(); await p.getByRole('button', { name: /^1/ }).click(); await p.getByRole('button', { name: 'Đúng', exact: true }).click(); await p.waitForTimeout(300); assert.equal(await p.getByTestId('score').innerText(), '3,3')
  },
}
