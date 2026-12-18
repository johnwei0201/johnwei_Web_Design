// 取得 public/ 內檔案的正確路徑（配合 vite base 設定）
export const asset = (path) => `${import.meta.env.BASE_URL}${path.replace(/^\//, '')}`
