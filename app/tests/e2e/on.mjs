export default {
  async 'on-the'({ p, U, assert, idb }) {
    await p.goto(U + '/on?mon=ce'); await p.getByRole('button', { name: /Ôn 20 thẻ/ }).click(); await p.getByText('Còn 20 thẻ').waitFor()
    await p.keyboard.press('Space'); await p.keyboard.press('3'); await p.getByText('Còn 19 thẻ').waitFor(); await p.getByRole('button', { name: 'Lật thẻ' }).click(); await p.getByRole('button', { name: /Quên/ }).click(); await p.waitForTimeout(400); await p.getByText('Còn 19 thẻ').waitFor()
    const c = await idb('cards'); assert.equal(c.length, 2); assert.deepEqual(c.map(x => x.interval).sort(), [0, 1])
    await p.getByRole('tab', { name: 'Công thức' }).click(); await p.locator('.katex').first().waitFor(); await p.getByRole('tab', { name: 'Thuật ngữ' }).click(); await p.getByPlaceholder('Tìm thuật ngữ').fill('du lieu'); await p.getByText('Dữ liệu (data)').waitFor(); await p.getByRole('tab', { name: 'Trọng tâm' }).click(); await p.getByText(/Đề hay cho SNR/).waitFor()
  },
  async 'cau-sai'({ p, U, assert }) {
    await p.goto(U + '/luyen?mon=os&chuong=os-ch01'); await p.getByRole('button', { name: 'Một đáp án', exact: true }).first().click(); await p.getByLabel('Số câu', { exact: true }).selectOption('10'); await p.getByRole('button', { name: 'Bắt đầu luyện' }).click()
    for (let i = 1; i <= 4; i++) { await p.getByText(`Câu ${i}/10`).waitFor(); await p.keyboard.press('1'); await p.keyboard.press('Enter'); await p.getByRole('button', { name: 'Câu tiếp' }).waitFor(); await p.keyboard.press('Enter') }
    await p.goto(U + '/on?mon=os&tab=sai'); await p.getByRole('button', { name: /Làm lại \d+ câu/ }).click(); await p.getByText('Chữa câu sai').first().waitFor(); assert.ok(p.url().includes('/luyen/s/'))
  },
}
