import { defineConfig } from 'vite';
import react from '@vitejs/plugin-react';
import { resolve } from 'node:path';

export default defineConfig({
  base: process.env.MOOL_BASE ?? '/',
  plugins: [react()],
  server: { fs: { allow: [resolve(__dirname, '..')] } },
  build: { target: 'es2020', chunkSizeWarningLimit: 900 },
});
