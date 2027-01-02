import { describe, expect, it } from 'vitest'
// @ts-expect-error mã sinh đề viết bằng JS
import { badLines, generate } from '../scripts/sinh-de-tu-luan.mjs'

const sets = generate() as { no: string; wan: { kind: string; links?: number[][]; flows: number[][] }; parity: { m: number; n: number; odd: boolean; data: number[][]; ok: number[][]; bad: number[][]; err: number[] }; q: { text: string; sol: string; svg: string }[] }[]

describe('đề tự luận WAN & Parity', () => {
  it('có ít nhất 25 bộ, mỗi bộ 2 câu, không hình nào trùng', () => {
    expect(sets.length).toBeGreaterThanOrEqual(25)
    expect(sets.every(s => s.q.length === 2)).toBe(true)
    expect(new Set(sets.flatMap(s => s.q.map(q => q.svg))).size).toBe(sets.length * 2)
    expect(new Set(sets.map(s => JSON.stringify(s.parity.ok))).size).toBe(sets.length)
  })
  it('parity: dữ liệu gốc đúng quy ước, lỗi đúng 1 bit và tìm ra được bằng giao điểm', () => {
    for (const { no, parity: p } of sets) {
      expect(badLines(p.ok, p.odd), no).toEqual({ rows: [], cols: [] })
      expect(badLines(p.bad, p.odd), no).toEqual({ rows: [p.err[0]], cols: [p.err[1]] })
      expect(p.ok.flat().filter((v, i) => v !== p.bad.flat()[i]).length, no).toBe(1)
      expect(p.err[0] < p.m && p.err[1] < p.n, no).toBe(true)
    }
  })
  it('WAN: đường truyền riêng chỉ chạy trên đường có nối', () => {
    for (const { no, wan } of sets) if (wan.kind === 'd') for (const [a, b] of wan.flows) expect(wan.links!.some(l => l.includes(a) && l.includes(b)), no).toBe(true)
  })
  it('hình và đề không lộ tên mô hình', () => {
    for (const s of sets) for (const t of [s.q[0].svg, s.q[0].text]) expect(t, s.no).not.toMatch(/専用|交換|パケット|đường truyền riêng|chuyển mạch|gói/)
  })
})
