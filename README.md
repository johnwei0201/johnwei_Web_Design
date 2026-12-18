# John Wei Portfolio

遊戲視覺設計作品集，使用 Vue 3 + Vite 製作，部署於 GitHub Pages。

## 開發

```bash
npm install
npm run dev      # 本機開發 http://localhost:5173
npm run build    # 打包到 dist/
```

## 新增作品

每一筆資料是一個專案：上方「Selected Works」輪播顯示 `cover`，點擊後頁面捲到下方展示區，以輪播顯示 `images` 裡的所有 banner。

1. 把圖片放到 `public/images/works/`
2. 在 `src/data/works.js` 的 `works` 陣列加一筆：

```js
{
  id: 6,
  title: '作品名稱',
  category: 'game-banner',
  year: 2025,
  cover: 'images/works/封面.jpg',          // 上方輪播用，建議約 4:1
  images: [                                 // 展示區輪播用，尺寸可以不同
    'images/works/banner-1.jpg',
    'images/works/banner-2.jpg',
  ],
}
```

## 專案結構

```
public/images/        網頁用圖片（由設計原稿轉出）
src/components/       SiteHeader、HeroSection、WorksCarousel、WorkLightbox…
src/views/            頁面（HomeView、其他頁暫為 PlaceholderView）
src/data/works.js     作品資料
src/styles/base.css   全站色彩、字體變數
```

## 部署

推送到 GitHub 的 `main` 分支後，`.github/workflows/deploy.yml` 會自動打包並發佈。
第一次需要到 repo 的 **Settings → Pages → Source** 選 **GitHub Actions**。
