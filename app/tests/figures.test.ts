import { expect, test } from 'vitest'
import { cells, levels, wave, usecase, expr, plot } from '../src/lib/figures'
const s = (n: string, b: string) => levels(n, b).map(([a, c]) => `${a}${c}`.replace(/-1/g, 'L').replace(/1/g, 'H')).join(' ')
test('dạng sóng khớp hình trong đáp án và quiz', () => {
  expect(s('Manchester', '01001110')).toBe('HL LH HL HL LH LH LH HL') // đáp án đề 2 – 20181
  expect(s('Manchester vi sai, trước cao', '01001110')).toBe('LH HL HL HL LH HL LH LH') // cùng đáp án
  expect(s('Manchester vi sai, trước cao', '10001101')).toBe('HL HL HL HL LH HL HL LH') // hình quiz 3 câu 6
  expect(s('AMI', '11100011')).toBe('HH LL HH 00 00 00 LL HH')
})
test('mảng bỏ tiền tố đánh dấu', () => { const o = cells('i | 0 1\na | *5 _'); expect(o).toContain('class="on"'); expect(o).not.toContain('*5'); expect(wave('01\nManchester')).not.toContain('NaN') })
const UC = 'hệ thống | Bán hàng\ntrái | Khách\nphải | Ngân hàng\ncột | Đặt hàng\ncột | Thanh toán\nKhách -- Đặt hàng\nĐặt hàng include Thanh toán\nThanh toán -- Ngân hàng'
test('use case vẽ đủ hình và quan hệ', () => { const o = usecase(UC); expect(o.match(/<ellipse/g)).toHaveLength(2); expect(o).toContain('«include»'); expect(o).not.toContain('NaN') })
test('use case báo lỗi khi quan hệ nhắc tới tên không có', () => { expect(() => usecase(UC + '\nKhách -- Không có')).toThrow() })

test('Đồ thị: tính đúng biểu thức, báo lỗi khi viết sai', () => {
  expect(expr('2*x^2-3')(2)).toBe(5)
  expect(expr('-x^2')(3)).toBe(-9)
  expect(expr('erfc(1)')(0)).toBeCloseTo(0.157299, 5)
  expect(expr('sinc(x)')(0)).toBe(1)
  expect(() => expr('2*y')).toThrow()
  const s = plot('x | 0 2 | t\ny | -1 1 | s(t)\nđường | 0,0 1,0 1,1 2,1\nđiểm | 1,1 đỉnh')
  expect(s).toContain('polyline')
  expect(s).toContain('đỉnh')
  expect(() => plot('vẽ | 1')).toThrow()
})
