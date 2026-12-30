export default {
  async 'bai-hoc'({ p, U, assert, idb }) {
    await p.goto(U + '/hoc'); await p.getByRole('heading', { name: 'Mạng máy tính' }).click()
    await p.getByRole('link', { name: /Chương 1/ }).first().click(); await p.getByRole('heading', { level: 1 }).waitFor()
    await p.getByRole('button', { name: 'Thêm ghi chú' }).click(); await p.getByPlaceholder(/Mẹo nhớ/).fill('nhớ mô hình OSI'); await p.getByText('Đã lưu').waitFor()
    await p.getByRole('button', { name: 'Đánh dấu đã học' }).click(); await p.getByRole('button', { name: 'Đã học xong' }).waitFor()
    await p.reload(); await p.getByRole('button', { name: 'Đã học xong' }).waitFor(); assert.equal(await p.getByPlaceholder(/Mẹo nhớ/).inputValue(), 'nhớ mô hình OSI')
    assert.equal((await idb('lessons'))[0].status, 'done')
    const imgs = p.locator('article img'); for (let i = 0; i < Math.min(3, await imgs.count()); i++) { await imgs.nth(i).scrollIntoViewIfNeeded(); await p.waitForFunction(x => x.complete && x.naturalWidth > 0, await imgs.nth(i).elementHandle()) }
  },
  async 'so-do'({ p, U }) { await p.goto(U + '/hoc/ktpm/lesson-ktpm-00-tong-quan'); await p.locator('article svg[id^=m]').first().waitFor({ timeout: 25000 }) },
  async 'luyen-tap'({ p, U, assert, idb }) {
    await p.goto(U + '/luyen?mon=is&chuong=is-ch03'); await p.getByRole('button', { name: 'Nhiều đáp án', exact: true }).first().click()
    await p.getByLabel('Số câu', { exact: true }).selectOption('10'); await p.getByRole('button', { name: 'Bắt đầu luyện' }).click()
    await p.getByText('Câu 1/10').waitFor(); const s = (await idb('sessions'))[0], Q = await (await fetch(U + '/kb/q-is.json')).json(), q = i => Q.find(x => x.id === s.qids[i])
    for (const k of q(0).answer) await p.keyboard.press(String(q(0).options.findIndex(o => o.key === k) + 1))
    await p.keyboard.press('Enter'); await p.getByRole('status').filter({ hasText: /^Đúng$/ }).waitFor()
    await p.keyboard.press('Enter'); await p.getByText('Câu 2/10').waitFor()
    await p.getByRole('group', { name: 'Phương án' }).getByRole('checkbox').nth(q(1).options.findIndex(o => !q(1).answer.includes(o.key))).click(); await p.getByRole('button', { name: 'Kiểm tra' }).click(); await p.getByText(/Chưa đúng\. Đáp án/).waitFor()
    await p.reload(); await p.getByText('Câu 2/10').waitFor(); await p.getByText(/Chưa đúng\. Đáp án/).waitFor()
    const a = await idb('attempts'); assert.deepEqual(a.map(x => x.score).sort(), [0, 1])
  },
  async 'tu-cham'({ p, U, assert, idb }) {
    await p.goto(U + '/luyen?mon=ttud'); await p.getByRole('button', { name: 'Lập trình', exact: true }).click(); await p.getByRole('button', { name: 'Bắt đầu luyện' }).click()
    await p.getByText('Test mẫu').waitFor(); await p.getByRole('button', { name: 'Tự chấm' }).click(); await p.getByRole('button', { name: 'Qua cả 5 test' }).click(); await p.waitForTimeout(300)
    assert.equal((await idb('attempts'))[0].score, 1)
  },
  // Thẻ UML như <include>, <extend> phải hiện thành chữ, không bị nuốt như HTML
  async 'the-uml'({ p, U, assert }) {
    const Q = await (await fetch(U + '/kb/q-ktpm.json')).json(), L = Q.filter(q => /<(include|extend|Interface)>/.test(q.text)); assert.ok(L.length >= 4)
    for (const q of L) { await p.goto(U + '/luyen?mon=ktpm'); await p.getByLabel('Tìm câu hỏi').fill(q.text.replace(/[*`$]/g, '').split(/[<\n]/)[0].trim().slice(0, 60)); const tag = q.text.match(/<(include|extend|Interface)>/)[0]; await p.locator('.md', { hasText: tag }).first().waitFor() }
  },
}
