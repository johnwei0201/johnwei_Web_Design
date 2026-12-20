<script setup>
import { ref, computed, watch, nextTick, onMounted, onBeforeUnmount } from 'vue'
import SectionTitle from '../components/SectionTitle.vue'
import { asset } from '../utils'
import { webdesign, webdesignPC } from '../data/webdesign'

// 網頁設計作品的左右輪播：桌機放 PC 版（橫式），手機放 M 版（直式，長頁面可在框內上下捲動）
const mq = window.matchMedia('(min-width: 861px)')
const isPC = ref(mq.matches)
const onMq = (e) => (isPC.value = e.matches)
onMounted(() => mq.addEventListener('change', onMq))
onBeforeUnmount(() => mq.removeEventListener('change', onMq))

const list = computed(() => (isPC.value ? webdesignPC : webdesign))
const total = computed(() => list.value.length)
const index = ref(0)
watch(isPC, () => (index.value = 0)) // 換成另一組圖時從第一張開始

function offsetOf(i) {
  const n = total.value
  let d = (((i - index.value) % n) + n) % n
  if (d > n / 2) d -= n
  return d
}
const go = (i) => (index.value = ((i % total.value) + total.value) % total.value)
const next = () => go(index.value + 1)
const prev = () => go(index.value - 1)

// 換張時，新的那張從頁面最上方開始看
const scrollers = ref([])
watch(index, async (i) => {
  await nextTick()
  const el = scrollers.value[i]
  if (el) el.scrollTop = 0
})

// 目前這張比框高（長頁面）→ 顯示「可上下捲動」提示
const frameRatio = computed(() => (isPC.value ? 9 / 16 : 1264 / 768)) // 框的高寬比
const isLong = computed(() => {
  const it = list.value[index.value]
  return it.h / it.w > frameRatio.value + 0.05
})

function onSlideClick(i) {
  if (offsetOf(i) !== 0) go(i)
}

// 左右滑動換張（上下滑動留給框內捲動）
let startX = null
let startY = null
function onPointerDown(e) {
  startX = e.clientX
  startY = e.clientY
}
function onPointerUp(e) {
  if (startX === null) return
  const dx = e.clientX - startX
  const dy = e.clientY - startY
  startX = null
  if (Math.abs(dx) > 50 && Math.abs(dx) > Math.abs(dy)) dx < 0 ? next() : prev()
}
function onKey(e) {
  if (e.key === 'ArrowRight') next()
  else if (e.key === 'ArrowLeft') prev()
}
</script>

<template>
  <section class="webdesign" :style="{ '--sky': `url(${asset('images/bg-sky-castle.jpg')})` }">
    <header class="webdesign__head">
      <!-- 標題顯示目前這張的檔名（照原樣，不轉大寫） -->
      <SectionTitle :text="list[index].title" style="text-transform: none; font-size: clamp(1rem, 1.3vw, 1.45rem); letter-spacing: 0.2em" />
    </header>

    <div class="wd" :class="{ 'wd--pc': isPC }" tabindex="0" aria-roledescription="carousel" aria-label="網頁設計作品" @keydown="onKey">
      <button class="arrow arrow--prev" aria-label="上一張" @click="prev">
        <img :src="asset('images/arrow-left.webp')" alt="" width="90" height="100" />
      </button>

      <div class="stage" @pointerdown="onPointerDown" @pointerup="onPointerUp" @pointercancel="startX = null">
        <figure
          v-for="(item, i) in list"
          :key="item.src"
          class="slide"
          :class="{
            'is-active': offsetOf(i) === 0,
            'is-side': Math.abs(offsetOf(i)) === 1,
            'is-far': Math.abs(offsetOf(i)) > 1,
          }"
          :style="{ '--d': offsetOf(i) }"
          :aria-hidden="i !== index"
          @click="onSlideClick(i)"
        >
          <div :ref="(el) => (scrollers[i] = el)" class="slide__scroll">
            <img
              :src="asset(item.src)"
              :alt="item.title"
              :width="item.w"
              :height="item.h"
              draggable="false"
              :loading="Math.abs(offsetOf(i)) <= 2 ? 'eager' : 'lazy'"
            />
          </div>
        </figure>
      </div>

      <button class="arrow arrow--next" aria-label="下一張" @click="next">
        <img :src="asset('images/arrow-right.webp')" alt="" width="90" height="100" />
      </button>

      <div class="info">
        <span class="info__hint" :class="{ 'is-on': isLong }">上下捲動，瀏覽完整頁面</span>
        <span class="info__count">{{ index + 1 }} / {{ total }}</span>
      </div>
    </div>
  </section>
</template>

<style scoped>
.webdesign {
  position: relative;
  isolation: isolate;
  min-height: 100vh;
  padding: calc(var(--header-h) + clamp(0.8rem, 1.6vw, 1.6rem)) 0 clamp(2rem, 4vw, 4rem);
  overflow-x: clip;
}
.webdesign::before {
  content: '';
  position: absolute;
  inset: 0;
  z-index: -1;
  background:
    radial-gradient(ellipse 60% 50% at 50% 40%, rgba(60, 46, 110, 0.25), transparent 70%),
    linear-gradient(180deg, var(--c-bg) 0%, rgba(11, 10, 23, 0.72) 40%, rgba(11, 10, 23, 0.6) 75%, var(--c-bg) 100%),
    var(--sky) center bottom / cover no-repeat;
}
.webdesign__head {
  text-align: center;
  margin-bottom: clamp(0.8rem, 1.4vw, 1.3rem);
}

/* 輪播：框的高度幾乎填滿一個畫面，寬度照手機設計稿比例 */
.wd {
  /* 比一個畫面高一點點（約加大 15%），往下捲一點就看到張數 */
  --frame-h: clamp(483px, calc((100svh - var(--header-h) - 11rem) * 1.15), 1150px);
  --frame-w: min(86vw, calc(var(--frame-h) * 768 / 1264));
  --gap: clamp(28px, 4vw, 70px);
  position: relative;
  outline: none;
}
.stage {
  position: relative;
  height: var(--frame-h);
  touch-action: pan-y;
  user-select: none;
}
.slide {
  position: absolute;
  top: 0;
  left: 50%;
  width: var(--frame-w);
  height: 100%;
  margin: 0;
  transform: translateX(-50%) translateX(calc(var(--d) * (var(--frame-w) + var(--gap)))) scale(0.86);
  transition:
    transform 0.35s cubic-bezier(0.33, 0.9, 0.3, 1),
    opacity 0.35s cubic-bezier(0.33, 0.9, 0.3, 1);
  border: 1px solid rgba(217, 183, 126, 0.35);
  box-shadow: 0 0 0 4px rgba(10, 9, 22, 0.9), 0 18px 50px rgba(0, 0, 0, 0.6);
  background: #07060f;
  cursor: pointer;
}
.slide.is-active {
  z-index: 2;
  transform: translateX(-50%);
  border-color: rgba(217, 183, 126, 0.75);
  box-shadow: 0 0 0 4px rgba(10, 9, 22, 0.95), 0 0 28px rgba(217, 183, 126, 0.25), 0 24px 60px rgba(0, 0, 0, 0.7);
  cursor: default;
}
/* 兩側的圖壓暗 */
.slide.is-side::after {
  content: '';
  position: absolute;
  inset: 0;
  background: rgba(5, 4, 12, 0.6);
  pointer-events: none;
}
.slide.is-far {
  opacity: 0;
  visibility: hidden;
  transition: none;
}
/* 框內：只有中間那張可以上下捲動 */
.slide__scroll {
  height: 100%;
  overflow: hidden;
  overscroll-behavior: contain;
  scrollbar-width: thin;
  scrollbar-color: rgba(217, 183, 126, 0.55) transparent;
}
.slide.is-active .slide__scroll {
  overflow-y: auto;
}
.slide__scroll img {
  display: block;
  width: 100%;
  height: auto;
}

/* 箭頭貼在中間那張的左右兩側 */
.arrow {
  position: absolute;
  top: calc(var(--frame-h) / 2);
  z-index: 5;
  width: clamp(40px, 3.4vw, 58px);
  transform: translate(-50%, -50%);
  transition: transform 0.3s var(--ease), filter 0.3s;
}
.arrow img {
  width: 100%;
  height: auto;
  filter: drop-shadow(0 4px 10px rgba(0, 0, 0, 0.7));
}
.arrow:hover {
  filter: brightness(1.2) drop-shadow(0 0 10px rgba(243, 200, 130, 0.6));
}
.arrow--prev {
  left: calc(50% - var(--frame-w) / 2 - var(--gap) / 2);
}
.arrow--next {
  left: calc(50% + var(--frame-w) / 2 + var(--gap) / 2);
}
.arrow--prev:hover {
  transform: translate(calc(-50% - 3px), -50%);
}
.arrow--next:hover {
  transform: translate(calc(-50% + 3px), -50%);
}

.info {
  display: flex;
  justify-content: space-between;
  align-items: baseline;
  gap: 1rem;
  width: var(--frame-w);
  margin: 1rem auto 0;
  font-family: var(--f-display);
  letter-spacing: 0.12em;
}
.info__hint {
  font-size: 0.85rem;
  color: var(--c-gold);
  opacity: 0;
  transition: opacity 0.3s;
}
.info__hint.is-on {
  opacity: 0.85;
}
.info__count {
  margin-left: auto;
  font-size: 0.9rem;
  color: var(--c-text-dim);
}

/* 桌機（PC 版橫式畫面）：16:9 的框，寬度取「畫面寬的 64%」與「可用高度換算的寬」較小者 */
.wd--pc {
  --frame-w: min(64vw, calc((100svh - var(--header-h) - 10rem) * 16 / 9));
  --frame-h: calc(var(--frame-w) * 9 / 16);
  --gap: clamp(24px, 3vw, 56px);
}

/* 手機：框幾乎滿版，箭頭固定在畫面左右兩側（可以壓在圖上） */
@media (max-width: 860px) {
  .wd {
    --frame-h: clamp(380px, calc(100svh - var(--header-h) - 8rem), 900px);
    --frame-w: min(calc(100vw - 24px), calc(var(--frame-h) * 768 / 1264));
  }
  .arrow--prev {
    left: 20px;
  }
  .arrow--next {
    left: calc(100% - 20px);
  }
}
</style>
