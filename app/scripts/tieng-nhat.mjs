// Môn Tiếng Nhật chuyên ngành: content/tieng-nhat/ (bai-7-N.md, cau-hoi-7-N.json, tu-vung.json) → cùng lược đồ với Knowledge Base.
import { readFileSync, readdirSync, existsSync, statSync } from 'node:fs'
import { join } from 'node:path'

const SECTIONS = ['Từ cơ bản: lớp học, thiết bị, ký hiệu', 'LAN và WAN', 'Giao thức truyền thông', 'Thiết bị kết nối LAN', 'Internet', 'Web', 'Địa chỉ IP', 'Lớp địa chỉ và mạng con', 'Tốc độ truyền của mạng', 'Kiểm soát lỗi']
/** "{漢字:かんじ}" → "漢字" */
export const noRuby = s => s.replace(/\{([^{}:]+):[^{}:]+\}/g, '$1')

export function readJapanese(dir) {
  if (!existsSync(dir)) return { mtime: 0 }
  const files = readdirSync(dir).sort(), text = f => readFileSync(join(dir, f), 'utf8').replace(/^\uFEFF/, '').replace(/\r\n/g, '\n'), has = new Set(files)
  const sid = 'jp', cid = n => `jp-7-${n}`, base = { subject_id: sid }
  const chapters = [], lessons = [], questions = [], exams = []
  const words = has.has('tu-vung.json') ? JSON.parse(text('tu-vung.json')) : []
  const flashcards = words.map((x, i) => ({
    ...base, id: `fc-jp-${x.sec}-${noRuby(x.w)}-${x.r}`, chapter_id: cid(x.sec), front: x.w, hint: null, source_refs: [], jp: x,
    back: [x.w !== x.r && `**${x.r}**`, x.m, x.ex && `\n${x.ex}`, x.exVi].filter(Boolean).join('\n'),
  }))
  SECTIONS.forEach((title, n) => {
    const f = `bai-7-${n}.md`, q = `cau-hoi-7-${n}.json`, name = n ? `7-${n} ${title}` : title
    let lesson = null
    if (has.has(f)) {
      const md = text(f), head = /^# (.+)\n/.exec(md)?.[1], sum = md.split(/^## Tóm tắt cần nhớ.*$/m)[1] || ''
      lesson = `lesson-jp-7-${n}`
      lessons.push({ ...base, id: lesson, chapter_id: cid(n), order: n, title: noRuby(head || name), is_overview: false, content_md: md, key_points: [...sum.matchAll(/^- (.+)$/gm)].map(m => m[1]), estimated_read_minutes: Math.max(5, Math.round(md.length / 900)) })
    }
    const Q = has.has(q) ? JSON.parse(text(q)) : []
    for (const x of Q) questions.push({
      ...base, id: x.id, chapter_id: cid(n), topic: name, type: 'mcq', question_number: +x.id.split('-').pop(), question_text: x.question, options: x.options, correct_answer: x.answer, correct_answer_text: null,
      answer_status: x.source === 'book' ? 'verified_from_source' : 'generated_key', content_origin: x.source === 'book' ? 'source' : 'generated',
      explanation: [x.explanation, x.question_vi && `**Dịch đề:** ${x.question_vi}`, x.term && `Đề thi FE: ${x.term}`].filter(Boolean).join('\n\n'), explanation_origin: x.source === 'book' ? 'source' : 'generated',
      source_images: [], diagrams: [], occurrences: [], option_explanations: {}, difficulty: null, practice: null,
    })
    chapters.push({ ...base, id: cid(n), order: n, title: name, lesson_id: lesson, question_count: Q.length, flashcard_count: words.filter(x => +x.sec === n).length })
  })
  for (const [kind, title, own] of [['past_exam', 'Chương 7 Mạng: câu đề thi FE thật', false], ['practice_set', 'Chương 7 Mạng: câu tự soạn', true]]) {
    const ids = questions.filter(q => (q.content_origin === 'generated') === own).map(q => q.id)
    if (ids.length) exams.push({ ...base, id: `exam-jp-${kind}`, title, term: null, kind, duration_minutes: Math.round(ids.length * 1.5), question_ids: ids, notes: null })
  }
  // Đề tự luận WAN & Parity: chỉ xuất hiện ở mục Đề thi, không vào Luyện tập
  const essays = has.has('de-tu-luan.json') ? JSON.parse(text('de-tu-luan.json')) : []
  for (const set of essays) {
    const ids = set.questions.map((x, i) => {
      const id = `q-jp-tl${set.no}-${i + 1}`
      questions.push({
        ...base, id, chapter_id: cid(i ? 9 : 1), topic: i ? 'Parity ngang và dọc' : 'Mô hình WAN', type: 'essay', question_number: i + 1, question_text: x.text, sol: x.sol, exam_only: true,
        options: [], correct_answer: null, correct_answer_text: null, answer_status: 'generated_key', content_origin: 'generated', explanation: null, explanation_origin: 'generated',
        source_images: [], diagrams: [], occurrences: [], option_explanations: {}, difficulty: null, practice: null,
      })
      return id
    })
    exams.push({ ...base, id: `exam-jp-tl${set.no}`, title: `Đề tự luận ${set.no}: WAN & Parity`, term: null, kind: 'essay_bank', group: 'Đề thi tự luận FE – WAN & Parity', duration_minutes: 30, question_ids: ids, notes: 'Trả lời bằng tiếng Nhật. Đáp án chỉ hiện sau khi nộp' })
  }
  const subject = { id: sid, kind: 'course', name: 'Tiếng Nhật chuyên ngành', short_name: 'Tiếng Nhật CN', question_count: questions.filter(q => !q.exam_only).length, lesson_count: lessons.length, flashcard_count: flashcards.length, formula_count: 0 }
  return { subject, chapters, lessons, flashcards, questions, exams, mtime: Math.max(statSync(dir).mtimeMs, ...files.map(f => statSync(join(dir, f)).mtimeMs)) }
}
