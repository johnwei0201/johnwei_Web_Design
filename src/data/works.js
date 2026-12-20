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
    button: '天堂M', // 選系列輪播下方按鈕的文字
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
    ],
  },
  {
    id: 'lineage-r',
    title: '天堂R',
    button: '天堂R',
    cover: 'images/works/covers/lineage-r.webp',
    images: [
      'images/works/lineage-r/01.webp',
      'images/works/lineage-r/02.webp',
      'images/works/lineage-r/03.webp',
      'images/works/lineage-r/04.webp',
      'images/works/lineage-r/05.webp',
      'images/works/lineage-r/06.webp',
      'images/works/lineage-r/07.webp',
      'images/works/lineage-r/08.webp',
      'images/works/lineage-r/09.webp',
      'images/works/lineage-r/10.webp',
      'images/works/lineage-r/11.webp',
      'images/works/lineage-r/12.webp',
      'images/works/lineage-r/13.webp',
      'images/works/lineage-r/14.webp',
      'images/works/lineage-r/15.webp',
      'images/works/lineage-r/16.webp',
      'images/works/lineage-r/17.webp',
      'images/works/lineage-r/18.webp',
      'images/works/lineage-r/19.webp',
    ],
  },
  {
    id: 'prasia',
    title: '波拉西亞戰記',
    button: '波拉西亞',
    cover: 'images/works/covers/prasia.webp',
    images: [
      'images/works/prasia/01.webp',
      'images/works/prasia/02.webp',
      'images/works/prasia/03.webp',
      'images/works/prasia/04.webp',
      'images/works/prasia/05.webp',
      'images/works/prasia/06.webp',
      'images/works/prasia/07.webp',
      'images/works/prasia/08.webp',
      'images/works/prasia/09.webp',
      'images/works/prasia/10.webp',
      'images/works/prasia/11.webp',
      'images/works/prasia/12.webp',
      'images/works/prasia/13.webp',
      'images/works/prasia/14.webp',
      'images/works/prasia/15.webp',
      'images/works/prasia/16.webp',
      'images/works/prasia/17.webp',
      'images/works/prasia/18.webp',
      'images/works/prasia/19.webp',
    ],
  },
  {
    id: 'other',
    title: 'Other',
    button: '其他banner',
    cover: 'images/works/covers/other.webp',
    images: [
      'images/works/other/01.webp',
      'images/works/other/02.webp',
      'images/works/other/03.webp',
      'images/works/other/04.webp',
      'images/works/other/05.webp',
      'images/works/other/06.webp',
      'images/works/other/07.webp',
      'images/works/other/08.webp',
      'images/works/other/09.webp',
      'images/works/other/10.webp',
      'images/works/other/11.webp',
      'images/works/other/12.webp',
    ],
  },
]
