import { defineConfig } from 'vite'
import react from '@vitejs/plugin-react'

export default defineConfig({
  plugins: [react()],
  server: {
    host: true,        // слушает 0.0.0.0 — доступно снаружи контейнера
    port: 5173,
    watch: {
      usePolling: true // hot reload работает внутри Docker
    }
  }
})