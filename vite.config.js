import { defineConfig } from 'vite'
import vue from '@vitejs/plugin-vue'

// base: './' 讓打包結果在 GitHub Pages 的任何路徑下都能運作
// （username.github.io 或 username.github.io/repo-name 皆可）
export default defineConfig({
  base: './',
  plugins: [vue()],
})
