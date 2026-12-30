import { defineConfig } from 'vitest/config'
import react from '@vitejs/plugin-react'
import tailwind from '@tailwindcss/vite'
import { fileURLToPath } from 'node:url'
// @ts-expect-error tệp .mjs không có kiểu
import { filesMiddleware } from './scripts/serve-files.mjs'
export default defineConfig({
  plugins: [react(), tailwind(), { name: 'examos-files', configureServer: s => { s.middlewares.use(filesMiddleware) } }],
  resolve: { alias: { '@': fileURLToPath(new URL('./src', import.meta.url)) } },
  server: { port: 5180, strictPort: true, host: 'localhost' },
  build: { assetsDir: 'static', chunkSizeWarningLimit: 900 },
  test: { include: ['tests/**/*.test.ts'], setupFiles: ['fake-indexeddb/auto'] },
})
