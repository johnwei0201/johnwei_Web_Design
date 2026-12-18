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

// 目前是從設計稿裁切的暫用圖，之後換成正式作品
export const works = [
  {
    id: 1,
    title: 'Lineage M — Key Visual',
    category: 'game-banner',
    year: 2025,
    cover: 'images/works/sample-01.jpg',
    images: ['images/works/sample-01.jpg', 'images/works/sample-04.jpg', 'images/works/sample-05.jpg'],
  },
  {
    id: 2,
    title: 'Dark Knight Campaign',
    category: 'event-visual',
    year: 2024,
    cover: 'images/works/sample-02.jpg',
    images: ['images/works/sample-02.jpg', 'images/works/sample-04.jpg'],
  },
  {
    id: 3,
    title: 'Witch & Cat Festival',
    category: 'event-visual',
    year: 2024,
    cover: 'images/works/sample-03.jpg',
    images: ['images/works/sample-03.jpg', 'images/works/sample-05.jpg'],
  },
  {
    id: 4,
    title: 'Castle Siege Banner',
    category: 'game-banner',
    year: 2023,
    cover: 'images/works/sample-04.jpg',
    images: ['images/works/sample-04.jpg', 'images/works/sample-01.jpg'],
  },
  {
    id: 5,
    title: 'Sky Realm Landing Page',
    category: 'web-visual',
    year: 2023,
    cover: 'images/works/sample-05.jpg',
    images: ['images/works/sample-05.jpg', 'images/works/sample-02.jpg', 'images/works/sample-03.jpg'],
  },
]
