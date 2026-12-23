import react from '@vitejs/plugin-react';
import { defineConfig } from 'vite';
import svgr from "vite-plugin-svgr";
import path from 'path';

// https://vite.dev/config/
export default defineConfig({
  plugins: [react(), svgr()],
  base: '/static/homebook/',
  build:{
    outDir: '../static/homebook',
    emptyOutDir: true,
    rolldownOptions: {
      output: {
        entryFileNames: "index.js",
        chunkFileNames: "[name].js",
        assetFileNames: "[name].[ext]"
      }
    }
  },
  resolve: {
    alias: {
      react: path.resolve(__dirname, "node_modules/react"),
    }
  }
})
