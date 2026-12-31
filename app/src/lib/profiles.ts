// Tài khoản trên thiết bị này: chọn là vào, không mật khẩu. Mỗi tài khoản có một kho IndexedDB riêng.
export type Profile = { id: string; name: string }
const LIST = 'examos-profiles', CURRENT = 'examos-profile'
// Tài khoản đầu (id rỗng) giữ kho "examos", nên dữ liệu đã có từ trước vẫn còn nguyên
const FIRST: Profile = { id: '', name: 'Tài khoản 1' }
const read = (k: string) => { try { return localStorage.getItem(k) } catch { return null } }

export function listProfiles(): Profile[] {
  try { const L = JSON.parse(read(LIST) || '') as Profile[]; if (L.length) return L } catch { /* chưa tạo tài khoản nào */ }
  return [FIRST]
}
export function currentProfile(): Profile { const id = read(CURRENT) || ''; return listProfiles().find(p => p.id === id) || listProfiles()[0]! }
/** Khóa localStorage hoặc tên kho riêng của tài khoản đang dùng. */
export const profileKey = (base: string) => { const { id } = currentProfile(); return id ? `${base}-${id}` : base }
/** Tải lại cả trang để mọi phần mở đúng kho của tài khoản mới. */
export function switchProfile(id: string) { localStorage.setItem(CURRENT, id); location.assign('/') }
export function addProfile(name: string) {
  const p = { id: crypto.randomUUID(), name }
  localStorage.setItem(LIST, JSON.stringify([...listProfiles(), p]))
  switchProfile(p.id)
}
