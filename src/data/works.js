// ─────────────────────────────────────────────────────────────
// 作品資料
// 每一筆 = 一個專案。
//   cover  ：上方「Selected Works」輪播顯示的封面圖
//   images ：點進專案後，下方展示區輪播的所有 banner（尺寸可以不同）
// 新增作品：把圖片放進 public/images/works/，再在下面加一筆資料即可。
// ─────────────────────────────────────────────────────────────

export const categories = [
  { id: 'game-banner', label: 'Game Banner' },
  { id: 'web-visual', label: 'Web Visual' },
  { id: 'event-visual', label: 'Event Visual' },
]

// 首頁「Selected Works」輪播的四個專案
// images 目前只有封面，之後把各專案的 banner 放進 public/images/works/ 再加進來
export const works = [
  {
    id: 'lineage-m',
    title: '天堂M',
    cover: 'images/works/covers/lineage-m.webp',
    images: ['images/works/covers/lineage-m.webp'],
  },
  {
    id: 'lineage-r',
    title: '天堂R',
    cover: 'images/works/covers/lineage-r.webp',
    images: ['images/works/covers/lineage-r.webp'],
  },
  {
    id: 'prasia',
    title: '波拉西亞戰記',
    cover: 'images/works/covers/prasia.webp',
    images: ['images/works/covers/prasia.webp'],
  },
  {
    id: 'other',
    title: 'Other',
    cover: 'images/works/covers/other.webp',
    images: ['images/works/covers/other.webp'],
  },
]
