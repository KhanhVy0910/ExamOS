import { expect, test } from 'vitest'
// @ts-expect-error tệp .mjs không có kiểu
import { splitSteps } from '../scripts/solutions.mjs'
test('tách các ý viết liền thành đoạn', () => {
  expect(splitSteps('1) A là 3. 2) B là $f(2) x$. 3) C.')).toBe('**1)** A là 3.\n\n**2)** B là $f(2) x$.\n\n**3)** C.')
  expect(splitSteps('Mở đầu. 1) A. 2) B.')).toBe('Mở đầu.\n\n**1)** A.\n\n**2)** B.')
  expect(splitSteps('Hàm f(1) và g(2) trả về 3.')).toBe('Hàm f(1) và g(2) trả về 3.')
  expect(splitSteps('1) k = 3; 3) 000; 4) 16')).toBe('**1)** k = 3\n\n**3)** 000\n\n**4)** 16')
  expect(splitSteps('An toàn: P1 (xong còn 2) → P2 (xong còn 3).')).toBe('An toàn: P1 (xong còn 2) → P2 (xong còn 3).')
  expect(splitSteps('Chỉ có 1) một ý.')).toBe('Chỉ có 1) một ý.')
})
