import { expect, test } from 'vitest'
import { cells, levels, wave } from '../src/lib/figures'
const s = (n: string, b: string) => levels(n, b).map(([a, c]) => `${a}${c}`.replace(/-1/g, 'L').replace(/1/g, 'H')).join(' ')
test('dạng sóng khớp hình trong đáp án và quiz', () => {
  expect(s('Manchester', '01001110')).toBe('HL LH HL HL LH LH LH HL') // đáp án đề 2 – 20181
  expect(s('Manchester vi sai, trước cao', '01001110')).toBe('LH HL HL HL LH HL LH LH') // cùng đáp án
  expect(s('Manchester vi sai, trước cao', '10001101')).toBe('HL HL HL HL LH HL HL LH') // hình quiz 3 câu 6
  expect(s('AMI', '11100011')).toBe('HH LL HH 00 00 00 LL HH')
})
test('mảng bỏ tiền tố đánh dấu', () => { const o = cells('i | 0 1\na | *5 _'); expect(o).toContain('class="on"'); expect(o).not.toContain('*5'); expect(wave('01\nManchester')).not.toContain('NaN') })
