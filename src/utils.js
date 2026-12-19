// 取得 public/ 內檔案的完整網址（配合 vite base 設定）
// 轉成絕對網址，避免放進 CSS 變數 url() 時被當成相對於 assets/ 的路徑
export const asset = (path) =>
  new URL(`${import.meta.env.BASE_URL}${path.replace(/^\//, '')}`, document.baseURI).href
