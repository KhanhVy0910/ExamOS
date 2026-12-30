import { expect, test } from 'vitest'
// @ts-expect-error tệp .mjs không có kiểu
import { pick, readForms } from '../scripts/solutions.mjs'
import { pickNext } from '../src/lib/grade'
import type { Question } from '../src/lib/types'
import type { Attempt } from '../src/lib/db'

test('mã rút gọn: dấu * và dãy số giữ số 0 ở đầu', () => {
  const ids = ['a-08', 'a-09', 'a-10', 'a-1x', 'b-1']
  expect(pick('a-08..10', ids)).toEqual(['a-08', 'a-09', 'a-10']); expect(pick('a-1*', ids)).toEqual(['a-10', 'a-1x']); expect(pick('a-09..11', ids)).toEqual([]); expect(pick('a', ids)).toEqual([])
})
const base = {
  questions: ['1', '2', '3', '4'].map(n => ({ id: 'q-m-x-' + n, subject_id: 'm' })), chapters: [{ id: 'm-ch01', lesson_id: 'l1', title: 'C1' }], lessonMd: () => '## Dạng 1: Tính $x$\n',
  exams: [['a', ['1']], ['b', ['1']], ['c', ['2']], ['d', ['2']], ['e', ['3']]].map(([n, L]) => ({ id: 'exam-m-' + n, subject_id: 'm', question_ids: (L as string[]).map(i => 'q-m-x-' + i) })),
}
test('xếp hạng theo số đề khác nhau, gộp và bỏ đề đúng khai báo', () => {
  const { out, err } = readForms('# m\ngộp đề: a b\nbỏ đề: e\n\n## Một | ch01 1\n> t\ncâu: x-1\n\n## Hai | ch01\n> t\ncâu: x-2..3\n', base)
  expect(err).toEqual([]); expect(out.m.exams).toBe(3)
  expect(out.m.forms.map((f: { name: string; exams: number; past: number }) => [f.name, f.exams, f.past])).toEqual([['Hai', 2, 1], ['Một', 1, 1]]); expect(out.m.forms[1].links).toEqual([{ lid: 'l1', id: 'h-dang-1-tinh-x', t: 'Tính $x$' }])
})
test('báo lỗi mã lạ, câu nằm ở hai dạng, chương lạ, thiếu "Dạng N"', () => {
  const { err } = readForms('# m\n## Một | ch01 9\n> t\ncâu: x-1 x-7\n\n## Hai | ch02\n> t\ncâu: x-1\n', base)
  expect(err).toHaveLength(4)
})
test('lượt kế tiếp: chưa làm, rồi sai, rồi đúng; câu từng ra thi trước', () => {
  const q = (id: string, past = 0) => ({ id, past }) as Question, h = (id: string, ...s: number[]) => [id, s.map(score => ({ score }) as Attempt)] as [string, Attempt[]]
  const L = [q('dung', 1), q('sai'), q('moi'), q('moithi', 2)], H = new Map([h('dung', 0, 1), h('sai', 1, 0)])
  expect(pickNext(L, H, 0).map(x => x.id)).toEqual(['moithi', 'moi', 'sai', 'dung']); expect(pickNext(L, H, 2)).toHaveLength(2)
})
