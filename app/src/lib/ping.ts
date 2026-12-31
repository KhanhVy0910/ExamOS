// Báo cho máy chủ biết thiết bị này đang dùng web. Bị chặn thì tải lại để hiện trang báo chặn.
export function startPing() {
  const ping = () => { if (document.visibilityState === 'visible') fetch('/api/ping', { method: 'POST' }).then(r => { if (r.status === 403) location.reload() }).catch(() => {}) }
  ping(); setInterval(ping, 60_000); document.addEventListener('visibilitychange', ping)
}
