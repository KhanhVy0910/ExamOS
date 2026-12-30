export type Theme = 'light' | 'dark' | 'system'
export const getTheme = () => (localStorage.getItem('examos-theme') as Theme) || 'system'
export const getZoom = () => Number(localStorage.getItem('examos-zoom')) || 1
export function applyTheme(t = getTheme()) { localStorage.setItem('examos-theme', t); document.documentElement.classList.toggle('dark', t === 'dark' || (t === 'system' && matchMedia('(prefers-color-scheme: dark)').matches)) }
export function applyZoom(z = getZoom()) { localStorage.setItem('examos-zoom', String(z)); document.documentElement.style.setProperty('--zoom', String(z)) }
export function initTheme() { applyTheme(); applyZoom(); matchMedia('(prefers-color-scheme: dark)').addEventListener('change', () => applyTheme()) }
