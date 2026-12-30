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
  // Dạng xếp giảm dần theo số đề; luyện một dạng chỉ lấy câu của dạng đó, câu từng ra thi trước; liên kết mở đúng mục trong bài học
  async 'theo-dang'({ p, U, assert, idb }) {
    const D = await (await fetch(U + '/kb/d-cn.json')).json(), f = D.forms[0]; assert.ok(D.forms.every((x, i, a) => !i || a[i - 1].exams >= x.exams))
    await p.goto(U + '/luyen?mon=cn'); await p.getByLabel('Hạng 1', { exact: true }).waitFor(); await p.getByRole('img', { name: `Có trong ${f.exams} trên ${D.exams} đề` }).first().waitFor()
    await p.getByLabel('Số câu mỗi lượt').selectOption('5'); await p.getByRole('button', { name: 'Luyện dạng ' + f.name }).click(); await p.getByText('Câu 1/5').waitFor()
    const s = (await idb('sessions'))[0], Q = new Map((await (await fetch(U + '/kb/q-cn.json')).json()).map(q => [q.id, q])); assert.equal(s.title, f.name); assert.ok(s.qids.every(i => f.qids.includes(i) && Q.get(i).past))
    await p.goto(U + '/luyen?mon=cn'); await p.getByRole('button', { name: new RegExp('^' + f.name) }).click(); await p.getByRole('link', { name: f.links[0].t }).click()
    await p.waitForFunction(id => { const e = document.getElementById(id); return e && Math.abs(e.getBoundingClientRect().top) < 120 }, f.links[0].id)
    await p.goto(U + '/luyen?mon=cn'); await p.getByRole('button', { name: /^Luyện lý thuyết C5/ }).click(); await p.getByText('Câu 1/10').waitFor()
    const t = (await idb('sessions')).find(x => x.title.startsWith('Lý thuyết')), used = new Set(D.forms.flatMap(x => x.qids)); assert.ok(t.qids.every(i => Q.get(i).cid === 'cn-ch05' && !used.has(i)))
    await p.goto(U + '/luyen?mon=tthcm'); await p.getByRole('heading', { name: 'Lý thuyết theo chương' }).waitFor(); assert.equal(await p.getByText('mức hay ra thi').count(), 0)
  },
  async 'tu-cham'({ p, U, assert, idb }) {
    await p.goto(U + '/luyen?mon=ttud&chuong=ttud-ch07'); await p.getByRole('button', { name: 'Lập trình', exact: true }).click(); await p.getByRole('button', { name: 'Bắt đầu luyện' }).click()
    await p.getByText('Test mẫu').waitFor(); await p.getByRole('button', { name: 'Tự chấm' }).click(); await p.getByRole('button', { name: 'Qua cả 5 test' }).click(); await p.waitForTimeout(300)
    assert.equal((await idb('attempts'))[0].score, 1)
  },
  // Thẻ UML như <include>, <extend> phải hiện thành chữ, không bị nuốt như HTML
  async 'the-uml'({ p, U, assert }) {
    const Q = await (await fetch(U + '/kb/q-ktpm.json')).json(), L = Q.filter(q => /<(include|extend|Interface)>/.test(q.text)); assert.ok(L.length >= 4)
    for (const q of L) { await p.goto(U + '/luyen?mon=ktpm&kieu=loc'); await p.getByLabel('Tìm câu hỏi').fill(q.text.replace(/[*`$]/g, '').split(/[<\n]/)[0].trim().slice(0, 60)); const tag = q.text.match(/<(include|extend|Interface)>/)[0]; await p.locator('.md', { hasText: tag }).first().waitFor() }
  },
}
