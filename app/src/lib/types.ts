export type Ref = { s: string; p: number[] }
export type Img = { src: string; caption: string }
export type QType = 'mcq' | 'multi_select' | 'true_false' | 'short_answer' | 'essay' | 'coding_problem'
export type AnswerStatus = 'verified_from_source' | 'inferred' | 'not_provided' | 'generated_key' | 'test_cases_only' | 'no_correct_option'
export type Difficulty = 'Dễ' | 'Trung bình' | 'Khó'
export type Question = {
  id: string; sid: string; cid: string | null; topic: string | null; type: QType; no: string | number | null; text: string
  options: { key: string; text: string; img?: Img }[]
  answer: string[]; answerText: string | null; any?: boolean; status: AnswerStatus
  why: string | null; whyBy: string | null; whyNot: Record<string, string>; refs: Ref[]; refNote: string | null; srcWhy: string | null
  conflict?: boolean; srcAnswer?: unknown; note: string | null; noteUser?: boolean; imgs: Img[]; alt: string[]; generated?: boolean
  /** Lời giải ExamOS viết lại */ sol?: string; /** Khái niệm, công thức liên quan */ know?: { t: string; md: string }[]
  diff: Difficulty | null
  practice: { title: string; input_format: string; output_format: string; constraints: string; tests: { test: number; input: string; output: string }[] } | null
  /** Chỉ dùng trong đề thi: không đưa vào luyện tập, không xem đáp án trước khi nộp */ examOnly?: boolean
  past: number; seen: (Ref & { no: string | number | null })[]
}
export type Lesson = { id: string; sid: string; cid: string | null; order: number; title: string; overview: boolean; md: string; keyPoints: string[]; minutes: number }
export type Concept = { id: string; cid: string | null; term: string; def: string; refs: Ref[] }
export type Formula = { id: string; cid: string | null; name: string; latex: string; vars: string[]; cond: string | null; ex: string | null; refs: Ref[] }
export type Card = { id: string; sid: string; cid: string | null; front: string; back: string; hint: string | null; refs: Ref[]; /** Từ vựng tiếng Nhật: từ, cách đọc, nghĩa */ jp?: { w: string; r: string; m: string; ex: string; exVi: string; star: string } }
export type SubjectData = { lessons: Lesson[]; concepts: Concept[]; formulas: Formula[]; cards: Card[] }
/** Một dạng bài: exams là số đề thi có dạng này, past là số câu từng ra thi. */
export type Form = { name: string; desc: string; cids: string[]; links: { lid: string; id: string; t: string }[]; qids: string[]; exams: number; past: number }
export type FormData = { exams: number; forms: Form[] }
export type Subject = { id: string; name: string; short: string; questions: number; lessons: number; cards: number; formulas: number }
export type Chapter = { id: string; sid: string; order: number; title: string; lessonId: string | null; questions: number; cards: number; past: number; gradable: number }
export type ExamSet = { id: string; sid: string; title: string; term: string | null; kind: string; minutes: number | null; qids: string[]; notes: string | null; group?: string }
export type ScheduledExam = { id: string; name: string; sid: string | null; type: string; date: string; time: string | null; priority: string | null; plan: string | null }
export type Core = {
  builtAt: string; subjects: Subject[]; chapters: Chapter[]
  lessons: Pick<Lesson, 'id' | 'sid' | 'cid' | 'order' | 'title' | 'overview' | 'minutes'>[]
  exams: ExamSet[]; sources: Record<string, { name: string; url: string | null }>
  schedule: { exams: ScheduledExam[]; days: { date: string; focus: string; main: string | null; evening: string | null; notes: string | null }[]; weeks: { period: string; focus: string; goal: string }[] }
}
