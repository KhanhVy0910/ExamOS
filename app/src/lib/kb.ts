// Tầng đọc kiến thức (chỉ đọc). Dữ liệu cá nhân nằm ở db.ts.
import { use } from 'react'
import type { Core, FormData, Question, SubjectData } from './types'

const cache = new Map<string, Promise<unknown>>()
function load<T>(name: string): Promise<T> {
  let p = cache.get(name)
  if (!p) {
    p = fetch(`/kb/${name}.json`).then(r => { if (!r.ok) throw new Error(`Không đọc được dữ liệu ${name} (HTTP ${r.status})`); return r.json() })
    p.catch(() => cache.delete(name))
    cache.set(name, p)
  }
  return p as Promise<T>
}
export const loadCore = () => load<Core>('core')
export const loadQuestions = (sid: string) => load<Question[]>('q-' + sid)
export const loadSubject = (sid: string) => load<SubjectData>('s-' + sid)

const many = new Map<string, Promise<Question[]>>()
export function loadQuestionsOf(sids: string[]) {
  const k = [...sids].sort().join()
  let p = many.get(k)
  if (!p) { p = Promise.all(k ? k.split(',').map(loadQuestions) : []).then(x => x.flat()); p.catch(() => many.delete(k)); many.set(k, p) }
  return p
}
export const useCore = () => use(loadCore())
export const useQuestions = (sid: string) => use(loadQuestions(sid))
export const useSubjectData = (sid: string) => use(loadSubject(sid))
export const useForms = (sid: string) => use(load<FormData>('d-' + sid))
export const useQuestionsOf = (sids: string[]) => use(loadQuestionsOf(sids))

/** Màu nhận diện môn, dùng chung cho mọi biểu đồ và nhãn. */
export const SUBJECT_COLOR: Record<string, string> = { ce: 'var(--s-ce)', cn: 'var(--s-cn)', is: 'var(--s-is)', os: 'var(--s-os)', ktpm: 'var(--s-ktpm)', ttud: 'var(--s-ttud)', tthcm: 'var(--s-tthcm)', jp: 'var(--s-jp)' }
export const subjectColor = (sid?: string | null) => (sid && SUBJECT_COLOR[sid]) || 'var(--s-other)'
export const chapterShort = (t: string) => t.replace(/^Chương\s+(\d+)\s*[:.]\s*/i, 'C$1 · ')
export const EXAM_KIND: Record<string, string> = { cuoi_ky: 'Cuối kỳ', giua_ky: 'Giữa kỳ', past_exam: 'Đề cũ', thi_thu: 'Thi thử', photo_exam: 'Đề chụp ảnh', lms_quiz: 'Quiz LMS', question_bank: 'Ngân hàng câu', exercise_set: 'Bài tập', practice_set: 'Bộ luyện', problem_bank: 'Bài code', essay_bank: 'Tự luận' }
export const TYPE_LABEL: Record<string, string> = { mcq: 'Một đáp án', multi_select: 'Nhiều đáp án', true_false: 'Đúng / Sai', short_answer: 'Trả lời ngắn', essay: 'Tự luận', coding_problem: 'Lập trình' }
