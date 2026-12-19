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
    // banner_天M 資料夾的作品（依編號排序）
    images: [
      'images/works/lineage-m/01.webp',
      'images/works/lineage-m/02.webp',
      'images/works/lineage-m/03.webp',
      'images/works/lineage-m/04.webp',
      'images/works/lineage-m/05.webp',
      'images/works/lineage-m/06.webp',
      'images/works/lineage-m/07.webp',
      'images/works/lineage-m/08.webp',
      'images/works/lineage-m/09.webp',
      'images/works/lineage-m/10.webp',
      'images/works/lineage-m/11.webp',
      'images/works/lineage-m/12.webp',
      'images/works/lineage-m/13.webp',
      'images/works/lineage-m/14.webp',
      'images/works/lineage-m/15.webp',
      'images/works/lineage-m/16.webp',
      'images/works/lineage-m/17.webp',
      'images/works/lineage-m/18.webp',
      'images/works/lineage-m/19.webp',
      'images/works/lineage-m/20.webp',
      'images/works/lineage-m/21.webp',
      'images/works/lineage-m/22.webp',
      'images/works/lineage-m/23.webp',
      'images/works/lineage-m/24.webp',
      'images/works/lineage-m/25.webp',
      'images/works/lineage-m/26.webp',
      'images/works/lineage-m/27.webp',
      'images/works/lineage-m/28.webp',
      'images/works/lineage-m/29.webp',
      'images/works/lineage-m/30.webp',
      'images/works/lineage-m/31.webp',
    ],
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
