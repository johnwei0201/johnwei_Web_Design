<script setup>
import { ref, computed, watch } from 'vue'
import { asset } from '../utils'
import WorkLightbox from './WorkLightbox.vue'

const props = defineProps({ work: { type: Object, required: true } })

const index = ref(0)
const lightbox = ref(null)
const images = computed(() => props.work.images?.length ? props.work.images : [props.work.cover])
const total = computed(() => images.value.length)

// 每張圖的長寬比（載入後記下），用來決定展示區高度與箭頭位置
const ratios = ref({})
const curRatio = computed(() => ratios.value[images.value[index.value]] ?? 1)

// 換專案時回到第一張
watch(() => props.work.id, () => (index.value = 0))

const go = (i) => (index.value = ((i % total.value) + total.value) % total.value)

// 每張相對於目前這張的位置：0 = 中間，-1 / 1 = 左右兩側（循環），其餘隱藏
function offsetOf(i) {
  const n = total.value
  let d = (((i - index.value) % n) + n) % n
  if (d > n / 2) d -= n
  return d
}
function onSlideClick(i, src) {
  const d = offsetOf(i)
  if (d === 0) openLightbox(src)
  else go(i)
}
const next = () => go(index.value + 1)
const prev = () => go(index.value - 1)

// 記下圖片比例，讓不同尺寸的 banner 都能放到最大、外框貼齊圖片
function onImgLoad(e, src) {
  const img = e.target
  const r = img.naturalWidth / img.naturalHeight
  img.style.setProperty('--r', r)
  ratios.value = { ...ratios.value, [src]: r }
}

function openLightbox(src) {
  lightbox.value = { title: props.work.title, year: props.work.year, image: src }
}

// 觸控滑動
let startX = null
const onPointerDown = (e) => (startX = e.clientX)
function onPointerUp(e) {
  if (startX === null) return
  const dx = e.clientX - startX
  startX = null
  if (Math.abs(dx) > 50) dx < 0 ? next() : prev()
}
function onKey(e) {
  if (e.key === 'ArrowRight') next()
  else if (e.key === 'ArrowLeft') prev()
}

// 麵包屑的 WORK：回到上方選系列的輪播
function backToWorks() {
  document.getElementById('works')?.scrollIntoView({ behavior: 'smooth' })
}
</script>

<template>
  <div class="showcase" :style="{ '--cr': curRatio }" tabindex="0" aria-roledescription="carousel" :aria-label="work.title" @keydown="onKey">
    <!-- 麵包屑：WORK 可以點，回到選系列；系列 LOGO 只顯示 -->
    <nav class="crumb" aria-label="目前位置">
      <button type="button" class="crumb__link" @click="backToWorks">Work</button>
      <span class="crumb__sep" aria-hidden="true">›</span>
      <img
        class="crumb__logo"
        :class="`crumb__logo--${work.id}`"
        :src="asset(`images/logos/${work.id}.webp`)"
        :alt="work.title"
        aria-current="page"
      />
    </nav>

    <button v-if="total > 1" class="arrow arrow--prev" aria-label="上一張" @click="prev">
      <img :src="asset('images/arrow-left.webp')" alt="" width="90" height="100" />
    </button>

    <!-- 固定高度的外框：換專案淡出淡入時高度不變，捲動位置才不會跑掉 -->
    <div class="frame">
    <Transition name="swap" mode="out-in">
      <div :key="work.id" class="viewport" @pointerdown="onPointerDown" @pointerup="onPointerUp" @pointercancel="startX = null">
        <figure
          v-for="(src, i) in images"
          :key="i + src"
          class="slide"
          :class="{
            'is-active': offsetOf(i) === 0,
            'is-prev': offsetOf(i) === -1,
            'is-next': offsetOf(i) === 1,
            'is-far': Math.abs(offsetOf(i)) > 1,
          }"
          :style="{ '--d': offsetOf(i) }"
          :aria-hidden="i !== index"
          @click="onSlideClick(i, src)"
        >
          <img :src="asset(src)" :alt="`${work.title}（${i + 1}/${total}）`" draggable="false"
            :loading="Math.abs(offsetOf(i)) <= 2 ? 'eager' : 'lazy'" @load="onImgLoad($event, src)" />
        </figure>
      </div>
    </Transition>
    </div>

    <button v-if="total > 1" class="arrow arrow--next" aria-label="下一張" @click="next">
      <img :src="asset('images/arrow-right.webp')" alt="" width="90" height="100" />
    </button>

    <div class="info">
      <span class="info__title">{{ work.title }}</span>
      <span class="info__meta">{{ [work.year, total > 1 ? `${index + 1} / ${total}` : ''].filter(Boolean).join(' · ') }}</span>
    </div>

    <WorkLightbox :work="lightbox" @close="lightbox = null" />
  </div>
</template>

<style scoped>
.showcase {
  --box-w: min(1630px, calc(100vw - 2 * clamp(56px, 6vw, 120px)));
  position: relative;
  width: var(--box-w);
  margin: 0 auto;
  outline: none;
  /* 捲到展示區時，圖片上緣貼齊選單列下方 */
  scroll-margin-top: calc(var(--header-h) + 0.75rem);
}

.showcase {
  /* 高度：幾乎填滿一個畫面（扣掉選單列），但不超過目前這張圖在寬度內需要的高度 */
  --box-h: clamp(240px, min(100svh - var(--header-h) - 1.5rem, var(--box-w) / var(--cr, 1)), 1100px);
  /* 目前這張圖實際顯示的寬度，箭頭貼著它的左右兩側 */
  --img-w: min(var(--box-w), var(--box-h) * var(--cr, 1));
}
.crumb {
  position: absolute;
  z-index: 5;
  top: 0.2rem;
  /* 對齊畫面左側、跟選單列的 LOGO 同一條線 */
  left: calc(50% - 50vw + clamp(1.25rem, 4.5vw, 4.75rem));
  display: flex;
  align-items: center;
  gap: 0.7rem;
  font-family: var(--f-display);
  font-size: 1.05rem;
  letter-spacing: 0.2em;
  text-transform: uppercase;
  color: rgba(217, 183, 126, 0.7);
  text-shadow: 0 1px 6px rgba(0, 0, 0, 0.9);
  pointer-events: none;
  user-select: none;
}
/* 手機：圖片比較窄，麵包屑放在圖片上方，不壓到圖 */
@media (max-width: 860px) {
  .showcase {
    /* 麵包屑的高度＋與圖片之間的空隙，避免 LOGO 壓到圖 */
    --crumb-h: 2.9rem;
    /* 手機：展示框幾乎滿版（左右各留 12px），箭頭維持在畫面兩側原位、可以壓在圖上 */
    --box-w: calc(100vw - 24px);
    padding-top: var(--crumb-h);
  }
  /* 麵包屑佔滿圖片上方那條空間，並上下置中 */
  .crumb {
    /* 往上 9px：讓它落在「上方系列輪播下緣」和「圖片上緣」的正中間 */
    top: -9px;
    height: var(--crumb-h);
    font-size: 0.85rem;
  }
}
.crumb__link {
  pointer-events: auto;
  cursor: pointer;
  font: inherit;
  letter-spacing: inherit;
  text-transform: inherit;
  color: inherit;
  transition: color 0.25s, text-shadow 0.25s;
}
.crumb__link:hover,
.crumb__link:focus-visible {
  color: var(--c-gold-light);
  text-shadow: 0 0 10px rgba(243, 210, 150, 0.6);
}
.crumb__sep {
  color: rgba(217, 183, 126, 0.45);
}
.crumb__sep {
  font-size: 1.3em;
}
/* 系列 LOGO：取代文字 */
.crumb__logo {
  display: block;
  height: clamp(30px, 2.6vw, 46px);
  width: auto;
  filter: drop-shadow(0 2px 6px rgba(0, 0, 0, 0.85));
}
/* 天堂R 的 LOGO 是上下三行的方形，需要高一點才看得清楚 */
.crumb__logo--lineage-r {
  height: clamp(46px, 4vw, 70px);
}
.frame {
  /* 展示列橫跨整個畫面寬，左右可以看到上一張 / 下一張 */
  position: relative;
  width: 100vw;
  margin-left: calc(50% - 50vw);
  height: var(--box-h);
  transition: height 0.5s var(--ease);
}
/* 畫面左右邊緣再壓一層漸暗，視線集中在中間 */
.frame::after {
  content: '';
  position: absolute;
  inset: 0;
  z-index: 3;
  pointer-events: none;
  background: linear-gradient(
    90deg,
    rgba(4, 3, 10, 0.95) 0%,
    transparent 30%,
    transparent 70%,
    rgba(4, 3, 10, 0.95) 100%
  );
}
.viewport {
  position: relative;
  height: 100%;
  touch-action: pan-y;
  user-select: none;
}
.slide {
  /* 中間這張與兩側圖片之間的空隙（要放得下箭頭） */
  --gap: clamp(60px, 3.6vw, 72px);
  position: absolute;
  top: 50%;
  left: 50%;
  width: var(--img-w);
  height: var(--box-h);
  margin: 0;
  display: grid;
  place-items: center;
  transform: translate(-50%, -50%) translateX(calc(var(--d) * (var(--img-w) * 0.95 + var(--gap)))) scale(0.9);
  /* 翻頁速度 */
  transition:
    transform 0.3s cubic-bezier(0.33, 0.9, 0.3, 1),
    opacity 0.3s cubic-bezier(0.33, 0.9, 0.3, 1);
  cursor: pointer;
}
.slide.is-active {
  z-index: 2;
  transform: translate(-50%, -50%);
  cursor: zoom-in;
}
/* 太遠的不顯示，也不做位移動畫（避免循環時從畫面另一端飛過來） */
.slide.is-far {
  opacity: 0;
  visibility: hidden;
  transition: none;
}
/* 兩側的圖：壓黑漸層，越靠外越暗 */
.slide::after {
  content: '';
  position: absolute;
  inset: 0;
  pointer-events: none;
  opacity: 0;
  transition: opacity 0.3s;
}
.slide.is-prev::after,
.slide.is-next::after {
  opacity: 1;
}
.slide.is-prev::after {
  background: linear-gradient(90deg, rgba(4, 3, 10, 0.92) 0%, rgba(4, 3, 10, 0.6) 100%);
}
.slide.is-next::after {
  background: linear-gradient(270deg, rgba(4, 3, 10, 0.92) 0%, rgba(4, 3, 10, 0.6) 100%);
}
/* banner 尺寸不一，等比縮放到展示區內 */
.slide img {
  max-width: 100%;
  max-height: 100%;
  width: auto;
  height: auto;
  border: 1px solid rgba(217, 183, 126, 0.55);
  box-shadow:
    0 0 0 4px rgba(10, 8, 20, 0.6),
    0 0 0 5px rgba(217, 183, 126, 0.25),
    0 24px 60px rgba(0, 0, 0, 0.7);
}
.slide:not(.is-active) img {
  border-color: rgba(217, 183, 126, 0.2);
}

.info {
  display: flex;
  justify-content: space-between;
  align-items: baseline;
  gap: 1rem;
  margin-top: 1.1rem;
  padding: 0 0.25rem;
  font-family: var(--f-display);
  letter-spacing: 0.12em;
}
.info__title {
  font-size: clamp(0.85rem, 1vw, 1.05rem);
  color: var(--c-gold-light);
  text-transform: uppercase;
}
.info__meta {
  font-size: 0.8rem;
  color: var(--c-text-dim);
}

/* 左右箭頭：放在目前這張與兩側圖片之間的空隙 */
.arrow {
  position: absolute;
  top: calc(var(--crumb-h, 0px) + var(--box-h) / 2);
  z-index: 5;
  width: clamp(40px, 3.4vw, 58px);
  transform: translateY(-50%);
  transition: transform 0.3s var(--ease), filter 0.3s, left 0.5s var(--ease);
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
  left: calc(50% - var(--img-w) / 2 - clamp(60px, 3.6vw, 72px) / 2);
  transform: translate(-50%, -50%);
}
.arrow--next {
  left: calc(50% + var(--img-w) / 2 + clamp(60px, 3.6vw, 72px) / 2);
  transform: translate(-50%, -50%);
}
.arrow--prev:hover {
  transform: translate(calc(-50% - 3px), -50%);
}
.arrow--next:hover {
  transform: translate(calc(-50% + 3px), -50%);
}

/* 換專案時的淡入 */
.swap-enter-active,
.swap-leave-active {
  transition: opacity 0.35s, transform 0.45s var(--ease);
}
.swap-enter-from {
  opacity: 0;
  transform: translateY(16px);
}
.swap-leave-to {
  opacity: 0;
}
/* 手機：箭頭固定在畫面左右兩側（放在最後，才能蓋過上面的位置設定） */
@media (max-width: 860px) {
  .arrow--prev {
    left: calc(50% - 50vw + 20px);
  }
  .arrow--next {
    left: calc(50% + 50vw - 20px);
  }
}
/* 手機：LOGO 高度限制在麵包屑那條空間內 */
@media (max-width: 860px) {
  .crumb__logo {
    height: 28px;
  }
  .crumb__logo--lineage-r {
    height: 42px;
  }
}
</style>
