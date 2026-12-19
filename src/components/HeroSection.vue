<script setup>
import { ref, onMounted, onBeforeUnmount } from 'vue'
import { asset } from '../utils'

// 往下捲時，背景上移、騎士下移（各最多 8%）→ 產生前後景的層次
const shift = ref(0)
let raf = 0
function onScroll() {
  cancelAnimationFrame(raf)
  raf = requestAnimationFrame(() => {
    // 捲到作品區（主視覺剛好被選單列蓋住）時移到最多
    const hero = document.querySelector('.hero')
    const header = parseFloat(getComputedStyle(document.documentElement).getPropertyValue('--header-h')) || 76
    const range = Math.max(1, (hero?.offsetHeight || 1) - header)
    shift.value = Math.min(1, Math.max(0, window.scrollY / range))
  })
}
onMounted(() => {
  onScroll()
  window.addEventListener('scroll', onScroll, { passive: true })
})
onBeforeUnmount(() => {
  cancelAnimationFrame(raf)
  window.removeEventListener('scroll', onScroll)
})

const scrollToWorks = () => document.getElementById('works')?.scrollIntoView({ behavior: 'smooth' })
</script>

<template>
  <section class="hero" :style="{ '--shift': shift }">
    <!-- 背景層：天空場景 + 右側主視覺 -->
    <div class="hero__bg" :style="{ backgroundImage: `url(${asset('images/bg-sky-castle.jpg')})` }" aria-hidden="true"></div>
    <!-- 主視覺分兩層：原圖背景（騎士已補掉）＋ 騎士 -->
    <div class="hero__art hero__layers" aria-hidden="true">
      <img class="layer layer--bg" :src="asset('images/hero-layers/bg-noknight.webp')" alt="" />
      <img class="layer layer--knight" :src="asset('images/hero-layers/knight.webp')" alt="" />
    </div>
    <div class="hero__shade" aria-hidden="true"></div>

    <!-- 左側星盤裝飾 -->
    <svg class="hero__astrolabe" viewBox="0 0 400 400" aria-hidden="true">
      <g fill="none" stroke="currentColor">
        <circle cx="200" cy="200" r="190" stroke-width="0.6" />
        <circle cx="200" cy="200" r="150" stroke-width="0.4" stroke-dasharray="2 6" />
        <circle cx="200" cy="200" r="110" stroke-width="0.6" />
        <path d="M200 0v400M0 200h400M58 58l284 284M342 58 58 342" stroke-width="0.3" />
      </g>
    </svg>

    <div class="hero__content">
      <h1 class="hero__title">
        <img :src="asset('images/title-portfolio.webp')" alt="John Wei Portfolio — Game Graphic Designer" width="1200" height="432" />
      </h1>
      <p class="hero__tagline">Bring the game world to life<br />with visual design.</p>
    </div>

    <button class="scroll" @click="scrollToWorks" aria-label="捲動到作品區">
      <svg class="scroll__mouse" viewBox="0 0 24 36" aria-hidden="true">
        <rect x="1" y="1" width="22" height="34" rx="11" fill="none" stroke="currentColor" stroke-width="1.4" />
        <line class="scroll__wheel" x1="12" y1="8" x2="12" y2="14" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" />
      </svg>
      <span>Scroll</span>
      <i class="scroll__diamond"></i>
    </button>
  </section>
</template>

<style scoped>
.hero {
  position: relative;
  /* 高度同時受寬度與視窗高度限制，讓第一屏就能看到完整的作品輪播 */
  height: clamp(470px, min(31.5vw, 100svh - 340px), 720px);
  overflow: hidden;
  isolation: isolate;
  border-bottom: 1px solid rgba(217, 183, 126, 0.35);
}
.hero__bg {
  position: absolute;
  inset: 0;
  z-index: -3;
  background-size: cover;
  background-position: center 30%;
  filter: brightness(0.42) saturate(1.15) hue-rotate(12deg);
  transform: scale(1.05);
}

/* 右側主視覺，左緣與上緣淡出融入背景 */
.hero__art {
  position: absolute;
  z-index: -2;
  right: 0;
  bottom: 0;
  height: 100%;
  width: auto;
  max-width: none;
  -webkit-mask-image: linear-gradient(90deg, transparent 0%, #000 28%), linear-gradient(180deg, transparent 0%, #000 22%);
  -webkit-mask-composite: source-in;
  mask-image: linear-gradient(90deg, transparent 0%, #000 28%), linear-gradient(180deg, transparent 0%, #000 22%);
  mask-composite: intersect;
}

/* 分層版：容器跟原圖同比例、同位置 */
.hero__layers {
  aspect-ratio: 792 / 410;
  overflow: hidden;
}
.layer {
  position: absolute;
  inset: 0;
  width: 100%;
  height: 100%;
  object-fit: cover;
}
/* 背景：往下捲時往上移（不縮放）；圖片下方多延伸 9%，上移時下緣不會露出空白 */
.layer--bg {
  height: 109%;
  object-fit: fill;
  transform: translateY(calc(var(--shift, 0) * -8% / 1.09));
  will-change: transform;
}
/* 騎士：往下捲時最多下移 8% */
.layer--knight {
  transform: translateY(calc(var(--shift, 0) * 8%));
  will-change: transform;
}

.hero__shade {
  position: absolute;
  inset: 0;
  z-index: -1;
  background:
    radial-gradient(ellipse 45% 70% at 22% 50%, rgba(10, 8, 24, 0.7), transparent 70%),
    linear-gradient(180deg, rgba(8, 7, 18, 0.35) 0%, transparent 25%, transparent 70%, rgba(8, 7, 18, 0.7) 100%);
}

.hero__astrolabe {
  position: absolute;
  left: -180px;
  top: 8%;
  width: 420px;
  color: rgba(217, 183, 126, 0.22);
  animation: spin 120s linear infinite;
  z-index: -1;
}

.hero__content {
  position: absolute;
  left: clamp(1.5rem, 9.5vw, 11rem);
  top: calc(var(--header-h) + clamp(1.2rem, 2.6vw, 3.5rem));
  width: clamp(300px, 26vw, 540px);
  text-align: center;
  animation: rise 1.2s var(--ease) both;
}
.hero__title {
  margin: 0;
}
.hero__title img {
  width: 100%;
  height: auto;
  filter: drop-shadow(0 6px 18px rgba(0, 0, 0, 0.65));
}
.hero__tagline {
  margin: clamp(1rem, 2.2vw, 2rem) 0 0;
  font-size: clamp(0.85rem, 0.95vw, 1.05rem);
  line-height: 1.6;
  letter-spacing: 0.06em;
  color: var(--c-text);
  text-shadow: 0 2px 8px rgba(0, 0, 0, 0.8);
  animation: rise 1.2s 0.25s var(--ease) both;
}

/* Scroll 指示 */
.scroll {
  position: absolute;
  left: 50%;
  bottom: 1.1rem;
  transform: translateX(-50%);
  display: flex;
  flex-direction: column;
  align-items: center;
  gap: 0.35rem;
  font-family: var(--f-display);
  font-size: 0.72rem;
  letter-spacing: 0.18em;
  text-transform: uppercase;
  color: var(--c-text);
}
.scroll__mouse {
  width: 22px;
  color: var(--c-text);
}
.scroll__wheel {
  animation: wheel 1.8s ease-in-out infinite;
}
.scroll__diamond {
  width: 7px;
  height: 7px;
  border: 1px solid var(--c-gold);
  transform: rotate(45deg);
  animation: bob 1.8s ease-in-out infinite;
}

@keyframes spin {
  to {
    transform: rotate(360deg);
  }
}
@keyframes rise {
  from {
    opacity: 0;
    transform: translateY(24px);
  }
}
@keyframes wheel {
  0% {
    transform: translateY(0);
    opacity: 1;
  }
  70% {
    transform: translateY(6px);
    opacity: 0;
  }
  100% {
    opacity: 0;
  }
}
@keyframes bob {
  50% {
    transform: translateY(4px) rotate(45deg);
  }
}

@media (max-width: 860px) {
  .hero {
    height: 100svh;
    min-height: 560px;
    max-height: 820px;
  }
  /* 手機／直式平板：騎士縮小放在標題下方到 SCROLL 上方之間，頭不會被標題切到 */
  .hero__art {
    --tag-b: clamp(255px, 240px + 9vw, 310px); /* 標題＋副標下緣 */
    --art-b: 78px; /* 留給 SCROLL 提示 */
    /* 圖中騎士頭頂在 15.2% 高度處 → 讓頭頂剛好落在副標下方 16px */
    height: calc((100% - var(--tag-b) - 16px - var(--art-b)) / 0.848);
    bottom: var(--art-b);
    right: auto;
    left: 50%;
    transform: translateX(-46%);
    opacity: 0.85;
    -webkit-mask-image: linear-gradient(180deg, transparent 0%, #000 22%, #000 88%, transparent 100%);
    mask-image: linear-gradient(180deg, transparent 0%, #000 22%, #000 88%, transparent 100%);
  }
  .hero__content {
    left: 50%;
    width: min(86vw, 420px);
    transform: translateX(-50%);
    animation: none;
  }
  .hero__shade {
    background: linear-gradient(180deg, rgba(8, 7, 18, 0.55), rgba(8, 7, 18, 0.2) 45%, rgba(8, 7, 18, 0.8));
  }
}
/* 手機：不需要滑鼠往下捲的提示 */
@media (max-width: 860px) {
  .scroll {
    display: none;
  }
}
</style>
