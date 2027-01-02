// Đọc ../knowledge-base/data (chỉ đọc), kiểm lược đồ, tách theo môn vào .generated/kb để web tải từng phần.
import { readFileSync, writeFileSync, mkdirSync, existsSync, statSync, readdirSync } from 'node:fs'
import { join, dirname } from 'node:path'
import { fileURLToPath } from 'node:url'
import { readJapanese } from './tieng-nhat.mjs'
import { composeLesson, makeRelated, readFixes, readForms, readLessons, readSolutions, splitSteps, tidy } from './solutions.mjs'

/** Dòng "@nhớ …" trong content/bai-hoc thay cho khung trọng tâm của bài gốc. */
const NHO = /^@nhớ .+\n?/gm
const keyPoints = (l, extra) => { const k = extra?.match(NHO); return k ? k.map(x => x.slice(5).trim()) : (l.key_points || []).map(tidy) }
const ROOT = join(dirname(fileURLToPath(import.meta.url)), '..'), KB = join(ROOT, '../knowledge-base'), OUT = join(ROOT, '.generated/kb')
const TYPES = new Set(['mcq', 'multi_select', 'true_false', 'short_answer', 'essay', 'coding_problem'])

export function buildData({ force = false, quiet = false } = {}) {
  const DANG = join(ROOT, 'content/dang-bai.md'), src = join(KB, 'data'), stamp = join(OUT, 'core.json')
  if (!existsSync(src)) throw new Error('Không tìm thấy ' + src)
  const sol = readSolutions(join(ROOT, 'content/loi-giai'))
  const fix = readFixes(join(ROOT, 'content/sua-de.md'))
  const add = readLessons(join(ROOT, 'content/bai-hoc'))
  const jp = readJapanese(join(ROOT, 'content/tieng-nhat'))
  const newest = Math.max(jp.mtime, statSync(fileURLToPath(new URL('./tieng-nhat.mjs', import.meta.url))).mtimeMs, sol.mtime, add.mtime, fix.mtime, statSync(DANG).mtimeMs, statSync(fileURLToPath(new URL('./solutions.mjs', import.meta.url))).mtimeMs, statSync(fileURLToPath(import.meta.url)).mtimeMs, ...readdirSync(src).map(f => statSync(join(src, f)).mtimeMs))
  if (!force && existsSync(stamp) && statSync(stamp).mtimeMs > newest) return false
  const J = f => JSON.parse(readFileSync(join(src, f + '.json'), 'utf8'))
  const subjects = J('subjects').filter(s => s.kind === 'course'), chapters = J('chapters'), lessons = J('lessons'), concepts = J('concepts'), formulas = J('formulas'), flashcards = J('flashcards'), questions = J('questions'), exams = J('exams'), assets = J('assets'), sources = J('sources'), schedule = J('schedule')
  if (jp.subject) { subjects.push(jp.subject); chapters.push(...jp.chapters); lessons.push(...jp.lessons); flashcards.push(...jp.flashcards); questions.push(...jp.questions); exams.push(...jp.exams) }
  const err = [], sid = new Set(subjects.map(s => s.id)), cid = new Set(chapters.map(c => c.id)), aid = new Map(assets.map(a => [a.id, a])), qid = new Set(questions.map(q => q.id)), srcId = new Set(sources.map(s => s.id))
  for (const [n, L] of Object.entries({ chapters, lessons, concepts, formulas, flashcards, questions, exams })) {
    const seen = new Set()
    for (const x of L) {
      if (!x.id || seen.has(x.id)) err.push(`${n}: id trống hoặc trùng ${x.id}`)
      seen.add(x.id)
      if (!sid.has(x.subject_id)) err.push(`${n} ${x.id}: môn lạ ${x.subject_id}`)
      if (x.chapter_id && !cid.has(x.chapter_id)) err.push(`${n} ${x.id}: chương lạ ${x.chapter_id}`)
    }
  }
  for (const q of questions) {
    if (!TYPES.has(q.type)) err.push(`${q.id}: loại lạ ${q.type}`)
    for (const i of [...q.source_images, ...q.diagrams, ...q.options.map(o => o.image_id).filter(Boolean)]) if (!aid.has(i)) err.push(`${q.id}: thiếu ảnh ${i}`)
  }
  for (const e of exams) for (const i of e.question_ids) if (!qid.has(i)) err.push(`${e.id}: thiếu câu ${i}`)
  for (const a of assets) if (!existsSync(join(KB, a.path))) err.push(`${a.id}: thiếu tệp ${a.path}`)
  err.push(...sol.err); for (const i of sol.out.keys()) if (!qid.has(i)) err.push(`lời giải cho câu không tồn tại: ${i}`)
  const byId = new Map(questions.map(q => [q.id, q])), shown = q => { const h = fix.out.get(q.id)?.hide || []; return [...q.source_images, ...q.diagrams].filter(i => !h.includes(i)) }
  err.push(...fix.err); for (const [i, x] of fix.out) { const q = byId.get(i); if (!q) err.push(`sửa đề không tồn tại: ${i}`); else for (const h of x.hide) if (![...q.source_images, ...q.diagrams].includes(h)) err.push(`${i}: không có hình ${h} để ẩn`) }
  for (const i of add.out.keys()) if (!lessons.some(l => l.id === i)) err.push(`content/bai-hoc: không có bài học ${i}`)
  const past = new Set(['giua_ky', 'cuoi_ky', 'past_exam', 'thi_thu', 'photo_exam'])
  const forms = readForms(readFileSync(DANG, 'utf8'), { questions, exams: exams.filter(e => past.has(e.kind)), chapters, lessonMd: i => { const l = lessons.find(l => l.id === i); return l && composeLesson(l.content_md, add.out.get(i)) } })
  err.push(...forms.err)
  if (err.length) throw new Error(`Knowledge Base có ${err.length} lỗi:\n` + err.slice(0, 60).join('\n'))

  const img = i => { const a = aid.get(i); return { src: '/kb-assets/' + a.path.replace(/^assets\//, ''), caption: a.caption || '' } }
  const refs = r => (r || []).filter(x => srcId.has(x.source_id)).map(x => ({ s: x.source_id, p: x.pages || [] }))
  const mdImg = t => t.replace(/\]\(assets\//g, '](/kb-assets/').replace(/^( *)\$\$([^$\n]+)\$\$ *$/gm, '\n$1$$$$\n$1$2\n$1$$$$\n')
  const inPast = new Map()
  for (const e of exams) if (past.has(e.kind)) for (const i of e.question_ids) inPast.set(i, (inPast.get(i) || 0) + 1)
  mkdirSync(OUT, { recursive: true })
  const W = (n, d) => writeFileSync(join(OUT, n + '.json'), JSON.stringify(d))
  for (const s of subjects) {
    const f = L => L.filter(x => x.subject_id === s.id), related = makeRelated(f(concepts), f(formulas)), own = q => { const x = sol.out.get(q.id); return x?.pages ? [{ s: q.source_id || q.occurrences?.[0]?.source_id || sources.find(z => z.subject_id === s.id)?.id, p: x.pages }] : null }
    const cById = new Map(f(concepts).map(c => [c.id, c])), fById = new Map(f(formulas).map(c => [c.id, c])), know = q => { const r = related(q); return [...r.cs.map(i => { const c = cById.get(i); return { t: c.term, md: c.definition } }), ...r.fs.map(i => { const c = fById.get(i); return { t: c.name, md: '$$\n' + c.latex + '\n$$' + (c.variables?.length ? '\n\n' + c.variables.map(v => '- ' + v).join('\n') : '') } })] }
    W('q-' + s.id, f(questions).map(q => ({
      id: q.id, sid: q.subject_id, cid: q.chapter_id, topic: q.topic, type: q.type, no: q.question_number, text: mdImg(fix.out.get(q.id)?.text ?? q.question_text),
      options: q.options.map(o => ({ key: o.key, text: o.text, img: o.image_id ? img(o.image_id) : undefined })),
      answer: q.correct_answer == null ? [] : [].concat(q.correct_answer), answerText: sol.out.has(q.id) && /^(Có hướng dẫn lời giải|Xem hình)/.test(q.correct_answer_text || '') ? null : splitSteps(q.correct_answer_text), any: q.accept_any || undefined, status: q.answer_status === 'not_provided' && !q.options.length && sol.out.has(q.id) && !/^\*\*Đề bị cắt/.test(sol.out.get(q.id).md) ? 'inferred' : q.answer_status,
      why: splitSteps(q.explanation), whyBy: q.explanation_origin, whyNot: q.option_explanations || {}, refs: own(q) || refs(q.lecture_refs), sol: sol.out.has(q.id) ? mdImg(sol.out.get(q.id).md) : q.sol, examOnly: q.exam_only, know: s.id === 'tthcm' ? [] : know(q), refNote: q.ref_note, srcWhy: q.source_explanation && q.source_explanation !== q.explanation ? q.source_explanation : null,
      conflict: q.conflict_with_source || undefined, srcAnswer: q.conflict_with_source ? q.source_answer : undefined, note: q.provenance?.notes || null, noteUser: s.data_origin === 'claude-knowledge' || undefined,
      imgs: shown(q).map(img), alt: (q.alt_answers || []).map(a => a.text ?? String(a)), generated: q.content_origin === 'generated' || undefined,
      diff: q.difficulty, practice: q.practice, past: inPast.get(q.id) || 0, seen: (q.occurrences || []).filter(o => srcId.has(o.source_id)).map(o => ({ s: o.source_id, p: o.pages || [], no: o.no })),
    })))
    W('d-' + s.id, forms.out[s.id] || { exams: 0, forms: [] })
    W('s-' + s.id, {
      lessons: f(lessons).map(l => ({ id: l.id, sid: l.subject_id, cid: l.chapter_id, order: l.order, title: l.title, overview: l.is_overview, md: mdImg(composeLesson(l.content_md, add.out.get(l.id)?.replace(NHO, ''))), keyPoints: keyPoints(l, add.out.get(l.id)), minutes: l.estimated_read_minutes })),
      concepts: f(concepts).map(c => ({ id: c.id, cid: c.chapter_id, term: c.term, def: c.definition, refs: refs(c.source_refs) })),
      formulas: f(formulas).map(c => ({ id: c.id, cid: c.chapter_id, name: c.name, latex: c.latex, vars: c.variables || [], cond: c.conditions?.replace(' do Claude viết', ', không có trong slide'), ex: c.example, refs: refs(c.source_refs) })),
      cards: f(flashcards).map(c => ({ id: c.id, sid: c.subject_id, cid: c.chapter_id, front: c.front, back: c.back?.replace(' do Claude viết', ', không có trong slide'), hint: c.hint, refs: refs(c.source_refs), jp: c.jp })),
    })
  }
  const stat = {}
  for (const q of questions) { const k = q.chapter_id || q.subject_id + '-none', t = (stat[k] ||= { total: 0, gradable: 0, past: 0 }); t.total++; if (q.options.length && q.correct_answer != null) t.gradable++; if (inPast.has(q.id)) t.past++ }
  W('core', {
    builtAt: new Date().toISOString(),
    subjects: subjects.map(s => ({ id: s.id, name: s.name, short: s.short_name, questions: s.question_count, lessons: s.lesson_count, cards: s.flashcard_count, formulas: s.formula_count })),
    chapters: chapters.map(c => ({ id: c.id, sid: c.subject_id, order: c.order, title: c.title, lessonId: c.lesson_id, questions: c.question_count, cards: c.flashcard_count, past: stat[c.id]?.past || 0, gradable: stat[c.id]?.gradable || 0 })),
    lessons: lessons.map(l => ({ id: l.id, sid: l.subject_id, cid: l.chapter_id, order: l.order, title: l.title, overview: l.is_overview, minutes: l.estimated_read_minutes })),
    exams: exams.map(e => ({ id: e.id, sid: e.subject_id, title: e.title, term: e.term, kind: e.kind, minutes: e.duration_minutes, qids: e.question_ids, notes: e.notes, group: e.group })),
    sources: Object.fromEntries(sources.map(s => { const p = s.source_path || ''; const open = /\.pdf$/i.test(p) && !p.includes('!/') && existsSync(join(ROOT, '..', p)); return [s.id, { name: p.split('/').pop(), url: open ? '/materials/' + p.replace(/^input-materials\//, '').split('/').map(encodeURIComponent).join('/') : null }] })),
    schedule: {
      exams: schedule.exams.map(e => ({ id: e.id, name: e.subject_name, sid: e.kb_subject_id, type: e.exam_type, date: e.exam_date_iso, time: e.exam_time, priority: e.priority, plan: e.preparation_plan })),
      days: schedule.study_days.map(d => ({ date: d.date_iso, focus: d.focus, main: d.afternoon_or_main_task, evening: d.evening_or_secondary_task, notes: d.notes })),
      weeks: schedule.weekly_goals.map(w => ({ period: w.period, focus: w.focus, goal: w.deliverables })),
    },
  })
  if (!quiet) console.log(`Dữ liệu: ${subjects.length} môn, ${lessons.length} bài, ${questions.length} câu, ${exams.length} bộ đề, ${flashcards.length} thẻ → .generated/kb`)
  return true
}
if (process.argv[1] && import.meta.url.endsWith(process.argv[1].replace(/\\/g, '/').split('/').pop())) buildData({ force: true })
