<script setup>
import HeroSection from '../components/HeroSection.vue'
import SectionTitle from '../components/SectionTitle.vue'
import { ref, nextTick, onMounted, onBeforeUnmount } from 'vue'
import WorksCarousel from '../components/WorksCarousel.vue'
import ProjectShowcase from '../components/ProjectShowcase.vue'
import { works } from '../data/works'
import { asset } from '../utils'

// 下方展示區目前顯示的專案（預設第一個）
const selected = ref(works[0])

const showcaseEl = () => document.querySelector('#showcase .showcase')

// 點上方輪播中間的作品：切換專案並捲到展示區
async function onSelect(work) {
  selected.value = work
  // 手機：選系列和作品展示在同一屏，下方已經跟著換了，不用捲動（避免畫面上下跳）
  if (window.innerWidth <= 860) return
  await nextTick()
  // 對準展示框本身（scroll-margin 讓圖片上緣剛好貼齊選單列下方）
  showcaseEl()?.scrollIntoView({ behavior: 'smooth', block: 'start' })
}

// 手動捲動停在展示區附近時，自動對齊到「整屏都是作品」的位置
const SNAP_RANGE = 200 // px：離對齊位置多近才吸附
let snapTimer = null
// 離「展示區對齊位置」還差多少（px）。頁面太短捲不到那裡時（例如手機），以捲到底為準
function showcaseDist() {
  // 手機：選系列和作品展示同在「第二屏」，以作品區上緣貼齊選單列為準（不再往下吸到底，蓋住選系列）
  const el = window.innerWidth <= 860 ? document.getElementById('works') : showcaseEl()
  if (!el) return null
  const margin = parseFloat(getComputedStyle(el).scrollMarginTop) || 0
  const want = el.getBoundingClientRect().top - margin
  const maxScroll = document.documentElement.scrollHeight - window.innerHeight
  return Math.min(want, maxScroll - window.scrollY)
}
function snapToShowcase() {
  if (jumping) return
  const diff = showcaseDist()
  if (diff === null) return
  if (Math.abs(diff) > 2 && Math.abs(diff) < SNAP_RANGE) {
    window.scrollBy({ top: diff, behavior: 'smooth' })
  }
}
// 展示區還在畫面下方時壓暗（越往下越暗），捲上來後逐漸變亮
const peek = ref(1)
function updatePeek() {
  const dist = showcaseDist() // 0 = 已停在展示區
  if (dist === null) return
  peek.value = Math.min(1, Math.max(0, dist / (window.innerHeight * 0.45)))
}

// 手機首頁：在第一屏時，點任一處或往下滑一點點，就快速捲到第二屏（選系列＋作品展示）
// 不用瀏覽器內建的 smooth（太慢、手指一碰就會中斷），改用自己的動畫
const JUMP_MS = 400
let jumping = false
const isMobile = () => window.innerWidth <= 860
const onFirstScreen = () => {
  const d = showcaseDist()
  return d !== null && d > 2
}
function jumpToWorks() {
  const d = showcaseDist()
  if (jumping || d === null || d <= 2) return
  jumping = true
  // 動畫期間關掉全站的 smooth 捲動，每一格都直接定位
  const html = document.documentElement
  html.style.scrollBehavior = 'auto'
  const from = window.scrollY
  const t0 = performance.now()
  const step = (now) => {
    const p = Math.min(1, (now - t0) / JUMP_MS)
    const ease = 1 - Math.pow(1 - p, 3)
    window.scrollTo(0, from + d * ease)
    if (p < 1) requestAnimationFrame(step)
    else {
      html.style.scrollBehavior = ''
      jumping = false
      updatePeek()
    }
  }
  requestAnimationFrame(step)
}
let touchY = null
function onTouchStart(e) {
  touchY = isMobile() && onFirstScreen() ? e.touches[0].clientY : null
}
function onTouchMove(e) {
  if (jumping) {
    e.preventDefault() // 動畫中不讓手指拖動頁面，避免互相拉扯
    return
  }
  if (touchY === null) return
  // 手指往上推（頁面往下捲）超過 8px → 接手，直接捲到第二屏
  if (touchY - e.touches[0].clientY > 8) {
    e.preventDefault()
    touchY = null
    jumpToWorks()
  }
}
function onHeroClick() {
  if (isMobile()) jumpToWorks()
}

function onScroll() {
  updatePeek()
  clearTimeout(snapTimer)
  snapTimer = setTimeout(snapToShowcase, 160)
}
onMounted(() => {
  updatePeek()
  window.addEventListener('scroll', onScroll, { passive: true })
  window.addEventListener('resize', updatePeek)
  window.addEventListener('touchstart', onTouchStart, { passive: true })
  window.addEventListener('touchmove', onTouchMove, { passive: false })
})
onBeforeUnmount(() => {
  window.removeEventListener('scroll', onScroll)
  window.removeEventListener('resize', updatePeek)
  window.removeEventListener('touchstart', onTouchStart)
  window.removeEventListener('touchmove', onTouchMove)
  clearTimeout(snapTimer)
})
</script>

<template>
  <div class="home" :style="{ '--sky': `url(${asset('images/bg-sky-castle.jpg')})` }">
    <HeroSection @click="onHeroClick" />

    <section id="works" class="works-section">
      <!-- 標題顯示目前輪播中間的系列名稱（照原樣，不轉大寫） -->
      <SectionTitle :text="selected.button || selected.title" style="text-transform: none; font-size: clamp(1.2rem, 1.75vw, 1.95rem)" />
      <WorksCarousel @select="onSelect" @change="(w) => (selected = w)" />
    </section>

    <!-- 專案展示區：點上方作品後顯示該專案的所有 banner -->
    <section id="showcase" class="showcase-section" :class="{ 'is-dim': peek > 0.15 }" :style="{ '--peek': peek }" aria-label="作品展示">
      <ProjectShowcase v-if="selected" :work="selected" />
    </section>
  </div>
</template>

<style scoped>
.home {
  position: relative;
  isolation: isolate;
}
/* 下方的浮空城背景 */
.home::before {
  content: '';
  position: absolute;
  inset: 0;
  z-index: -1;
  background:
    linear-gradient(180deg, var(--c-bg) 0%, rgba(11, 10, 23, 0.55) 35%, rgba(11, 10, 23, 0.6) 70%, var(--c-bg) 100%),
    var(--sky) center bottom / cover no-repeat;
  filter: saturate(0.9);
}

.works-section {
  position: relative;
  padding: clamp(0.6rem, 1vw, 1.1rem) 0 clamp(0.5rem, 0.8vw, 0.9rem);
  scroll-margin-top: var(--header-h);
  overflow-x: clip;
}
/* 作品區上半部深色帶 */
.works-section::before {
  content: '';
  position: absolute;
  inset: 0 0 auto;
  height: 62%;
  z-index: -1;
  background: linear-gradient(180deg, rgba(8, 7, 16, 0.94) 0%, rgba(8, 7, 16, 0.85) 75%, transparent 100%);
}

.showcase-section {
  position: relative;
  padding: clamp(0.6rem, 1.15vw, 1.3rem) 0 clamp(3rem, 6vw, 6rem);
  overflow-x: clip;
}
/* 展示區還在下方（被壓暗）時，點了不會有反應 */
.showcase-section.is-dim > * {
  pointer-events: none;
}
/* 展示區還在下方時的漸層壓暗（--peek：1 = 最暗，0 = 完全顯示） */
.showcase-section::after {
  content: '';
  position: absolute;
  /* 從區塊上方一點點開始，完全透明，再慢慢變暗：不會有明顯分界 */
  inset: -10vh 0 0;
  z-index: 10;
  pointer-events: none;
  opacity: var(--peek, 0);
  background: linear-gradient(
    180deg,
    rgba(4, 3, 10, 0) 0,
    rgba(4, 3, 10, 0.25) 18vh,
    rgba(4, 3, 10, 0.6) 34vh,
    rgba(4, 3, 10, 0.9) 52vh,
    rgba(4, 3, 10, 0.96) 70vh,
    rgba(4, 3, 10, 0.96) 100%
  );
}
/* 展示區背景壓暗，讓作品更突出（上下邊緣漸層過渡） */
.showcase-section::before {
  content: '';
  position: absolute;
  inset: -10vh 0 0;
  z-index: -1;
  background: linear-gradient(
    180deg,
    transparent 0,
    rgba(4, 3, 10, 0.3) 12vh,
    rgba(4, 3, 10, 0.6) 24vh,
    rgba(4, 3, 10, 0.78) 36vh,
    rgba(4, 3, 10, 0.78) calc(100% - 12vh),
    transparent 100%
  );
  pointer-events: none;
}
/* 手機：作品區的壓暗只留在展示區本身，不往上蓋到選系列的輪播 */
@media (max-width: 860px) {
  .showcase-section::before,
  .showcase-section::after {
    inset: 0;
  }
}
/* 手機：麵包屑會往上疊到區塊交界處；Safari 會把超出區塊上緣的部分切掉，
   所以把展示區的上緣往上延伸 16px（同時多 16px 內距，內容位置不變），讓麵包屑完整落在區塊內 */
@media (max-width: 860px) {
  .showcase-section {
    margin-top: -16px;
    padding-top: calc(clamp(0.6rem, 1.15vw, 1.3rem) + 16px);
  }
}
</style>
