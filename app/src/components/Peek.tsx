import { useState } from 'react'
import { Button } from '@/ui/ui'
import { Explain, QuestionBody, QuestionMeta } from './QuestionView'
import type { Question } from '@/lib/types'
/** Xem nhanh một câu, bấm mới hiện đáp án. */
export function Peek({ q }: { q: Question }) {
  const [on, set] = useState(false)
  return <div className="grid gap-5"><QuestionMeta q={q} reveal={on} /><QuestionBody q={q} value={undefined} onChange={() => {}} reveal={on} disabled />{on ? <Explain q={q} /> : <Button v="main" onClick={() => set(true)} className="justify-self-start">Xem đáp án</Button>}</div>
}
