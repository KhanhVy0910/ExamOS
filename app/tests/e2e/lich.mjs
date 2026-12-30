const drag = async (p, a, b) => { await p.mouse.move(a.x, a.y); await p.mouse.down(); await p.mouse.move(a.x + 6, a.y + 6, { steps: 3 }); await p.mouse.move(b.x, b.y, { steps: 12 }); await p.waitForTimeout(120); await p.mouse.up(); await p.waitForTimeout(350) }
// Tâm ô (cột ngày cuối tuần đang xem, giờ hh:mm) của lịch tuần
const slot = (p, time, col = 6) => p.evaluate(([t, c]) => { const s = document.querySelector(`.fc-timegrid-slot-lane[data-time="${t}:00"]`); s.scrollIntoView({ block: 'center' }); const r = s.getBoundingClientRect(), d = document.querySelectorAll('.fc-timegrid-col[data-date]')[c].getBoundingClientRect(); return { x: d.x + d.width / 2, y: r.y + 4 } }, [time, col])
const hm = t => new Date(t).toTimeString().slice(0, 5)
export default {
  async 'lich-tao-keo'({ p, U, assert, idb }) {
    await p.setViewportSize({ width: 1500, height: 1000 }); await p.goto(U + '/lich'); await p.locator('.fc-timegrid').waitFor(); await p.getByRole('button', { name: 'Next' }).or(p.locator('.fc-next-button')).first().click()
    let s = await slot(p, '14:00'); await p.mouse.click(s.x, s.y); await p.getByRole('dialog').waitFor(); assert.equal(await p.getByLabel('Từ', { exact: true }).inputValue(), '14:00'); assert.equal(await p.getByLabel('Đến', { exact: true }).inputValue(), '15:00')
    await p.getByRole('dialog').getByLabel(/^Môn/).selectOption('cn'); await p.getByText('Lặp lại hằng tuần').click(); await p.getByRole('dialog').locator('input[type=number]').fill('3'); await p.getByRole('button', { name: 'Thêm vào lịch' }).click(); await p.getByRole('dialog').waitFor({ state: 'hidden' })
    let e = (await idb('events')).sort((a, b) => a.start - b.start); assert.equal(e.length, 3); assert.equal(e[1].start - e[0].start, 7 * 864e5); assert.equal(e[0].title, 'Luyện câu hỏi: Mạng máy tính')
    // dời sang 16:00, ba ngày trước
    await slot(p, '15:00'); let b = await p.locator('.fc-timegrid-event').first().boundingBox(); const to = await p.evaluate(() => { const r = document.querySelector('.fc-timegrid-slot-lane[data-time="16:00:00"]').getBoundingClientRect(), d = document.querySelectorAll('.fc-timegrid-col[data-date]')[3].getBoundingClientRect(); return { x: d.x + d.width / 2, y: r.y + 5 } })
    await drag(p, { x: b.x + b.width / 2, y: b.y + 9 }, to); const m = (await idb('events')).find(x => x.id === e[0].id); assert.equal(hm(m.start), '16:00'); assert.equal(m.end - m.start, 36e5); assert.equal(new Date(m.start).getDate() !== new Date(e[0].start).getDate(), true)
    // kéo mép dưới dài thêm
    const ev = p.locator('.fc-timegrid-event').first(); await ev.hover(); b = await ev.boundingBox(); await drag(p, { x: b.x + b.width / 2, y: b.y + b.height - 2 }, { x: b.x + b.width / 2, y: b.y + b.height * 1.5 }); const z = (await idb('events')).find(x => x.id === e[0].id); assert.ok(z.end - z.start >= 80 * 6e4 && z.end - z.start <= 105 * 6e4, 'thời lượng ' + (z.end - z.start) / 6e4)
    // kéo gợi ý vào lịch
    s = await slot(p, '10:00', 1); const g = await p.locator('[data-drag]').first().boundingBox(); await drag(p, { x: g.x + 60, y: g.y + 14 }, s); e = await idb('events'); assert.equal(e.length, 4); const n = e.find(x => hm(x.start) === '10:00'); assert.ok(n && n.cid, 'gợi ý giữ chương')
    await p.reload(); await p.locator('.fc-timegrid').waitFor(); await p.locator('.fc-next-button').click(); await p.locator('.fc-timegrid-event').nth(1).waitFor(); for (const v of ['dayGridMonth', 'timeGridDay', 'timeGridWeek']) { await p.locator(`.fc-${v}-button`).click(); await p.locator(`.fc-${v}-view`).waitFor() }
  },
  async 'lich-buoi-lo'({ p, U, assert, idb }) {
    await p.setViewportSize({ width: 1500, height: 1000 }); await p.goto(U + '/lich'); await p.locator('.fc-timegrid').waitFor()
    await p.evaluate(() => new Promise(ok => { const r = indexedDB.open('examos'); r.onsuccess = () => { const t = r.result.transaction('events', 'readwrite'), s = Date.now() - 2 * 864e5; t.objectStore('events').put({ id: 'lo', title: 'Buổi bị lỡ', start: s, end: s + 27e5, sid: 'os', cid: null, kind: 'review', note: '', done: false, series: null }); t.oncomplete = () => { r.result.close(); ok() } } }))
    await p.reload(); await p.getByRole('tab', { name: /Chờ xếp lại/ }).click(); await p.locator('.fc-next-button').click(); const s = await slot(p, '09:00', 2), g = await p.locator('[data-drag]').first().boundingBox(); await drag(p, { x: g.x + 60, y: g.y + 14 }, s)
    const e = await idb('events'); assert.equal(e.length, 1); assert.equal(e[0].id, 'lo'); assert.equal(hm(e[0].start), '09:00'); assert.equal(e[0].end - e[0].start, 27e5); await p.getByText('Không có buổi nào bị lỡ').waitFor()
  },
  async 'cai-dat-lich-thi'({ p, U, assert, idb }) {
    await p.goto(U + '/cai-dat'); await p.getByRole('button', { name: /Mạng máy tính/ }).click(); await p.getByLabel('Giờ thi (nếu biết)').fill('09:30'); await p.getByRole('button', { name: 'Lưu', exact: true }).click(); await p.getByText(/09:30/).waitFor(); await p.getByText('Đã sửa', { exact: true }).waitFor()
    await p.getByRole('button', { name: /Nhật ngành/ }).click(); await p.getByRole('button', { name: 'Ẩn khỏi lịch' }).click(); await p.getByRole('button', { name: /hiện lại/ }).click(); await p.getByRole('button', { name: /Nhật ngành/ }).waitFor()
    await p.getByRole('radio', { name: 'Tối' }).click(); await p.getByRole('radio', { name: 'Lớn', exact: true }).click(); await p.reload(); assert.ok(await p.evaluate(() => document.documentElement.classList.contains('dark') && getComputedStyle(document.documentElement).fontSize === '17.6px')); assert.equal((await idb('examDates')).length, 1)
  },
}
