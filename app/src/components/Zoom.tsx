import { useState } from 'react'
import { Dialog } from '@/ui/ui'
import { cn } from '@/lib/util'
/** Ảnh nguồn: bấm để phóng to. Nền trắng vì hầu hết là ảnh chụp trang giấy hoặc slide. */
export function Zoomable({ src, caption, className }: { src: string; caption: string; className?: string }) {
  const [open, set] = useState(false), [bad, setBad] = useState(false)
  if (bad) return <span className="my-3 block rounded-lg border border-dashed p-4 text-sm text-faint">Không tải được ảnh{caption && `: ${caption}`}</span>
  return <><span className={cn('my-4 block', className)}><button type="button" onClick={() => set(true)} className="block max-w-full overflow-hidden rounded-lg border bg-white" aria-label={`Phóng to ảnh${caption ? ': ' + caption : ''}`}><img src={src} alt={caption} loading="lazy" onError={() => setBad(true)} className="max-h-[26rem] max-w-full object-contain" /></button>{caption && <span className="mt-1.5 block text-sm text-faint">{caption}</span>}</span>
    <Dialog open={open} onOpenChange={set} title={caption || 'Ảnh nguồn'} wide><img src={src} alt={caption} className="w-full rounded-lg bg-white" /></Dialog></>
}
