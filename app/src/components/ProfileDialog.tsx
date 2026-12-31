import { useState, type FormEvent } from 'react'
import { Check, UserRound } from 'lucide-react'
import { addProfile, currentProfile, listProfiles, switchProfile } from '@/lib/profiles'
import { Button, Dialog, input } from '@/ui/ui'
import { cn } from '@/lib/util'

export function ProfileDialog({ open, onOpenChange }: { open: boolean; onOpenChange: (b: boolean) => void }) {
  const [name, setName] = useState(''), cur = currentProfile()
  const add = (e: FormEvent) => { e.preventDefault(); if (name.trim()) addProfile(name.trim()) }
  return <Dialog open={open} onOpenChange={onOpenChange} title="Chọn tài khoản" desc="Bấm vào tên để vào, không cần đăng nhập. Mỗi tài khoản lưu tiến độ riêng trên thiết bị này.">
    <ul className="grid gap-1">{listProfiles().map(p => <li key={p.id}><button type="button" aria-current={p.id === cur.id || undefined} onClick={() => p.id === cur.id ? onOpenChange(false) : switchProfile(p.id)} className={cn('flex h-11 w-full items-center gap-3 rounded-lg border px-3 text-left font-medium hover:bg-sunk', p.id === cur.id && 'border-main bg-main-soft')}><UserRound className="size-4 shrink-0" /><span className="min-w-0 flex-1 truncate">{p.name}</span>{p.id === cur.id && <Check className="size-4 shrink-0" />}</button></li>)}</ul>
    <form onSubmit={add} className="mt-4 flex gap-2"><input className={input} value={name} maxLength={40} onChange={e => setName(e.target.value)} placeholder="Tên tài khoản mới" aria-label="Tên tài khoản mới" /><Button v="main" type="submit" disabled={!name.trim()}>Tạo</Button></form>
  </Dialog>
}
