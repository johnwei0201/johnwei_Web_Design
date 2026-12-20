<script setup>
import { ref, computed, onMounted, onBeforeUnmount, watch } from 'vue'
import { works } from '../data/works'
import { asset } from '../utils'

const AUTOPLAY_MS = 5000

const emit = defineEmits(['select', 'change'])

const current = ref(0)
const hovering = ref(false)

const list = computed(() => works)
const total = computed(() => list.value.length)

// 相對於目前作品的位置：0 = 中間，-1 / 1 = 左右兩側，其餘隱藏
function offsetOf(i) {
  const n = total.value
  let d = (((i - current.value) % n) + n) % n
  if (d > n / 2) d -= n
  return d
}

const go = (i) => (current.value = ((i % total.value) + total.value) % total.value)
const next = () => go(current.value + 1)
const prev = () => go(current.value - 1)
// 中間那張換了，就通知外面（下方展示區跟著換成這個系列）
watch(current, (i) => emit('change', list.value[i]))

function onSlideClick(i) {
  const d = offsetOf(i)
  if (d === 0) emit('select', list.value[i])
  else go(i)
}

// 自動輪播（滑鼠移入、分頁隱藏、或已捲到下方看作品時暫停）
let timer = null
const reduced = typeof matchMedia !== 'undefined' && matchMedia('(prefers-reduced-motion: reduce)').matches
const root = ref(null)
// 選系列的輪播還在畫面主要位置時才自動換（在看下方作品時，不要把系列換掉）
function inView() {
  const r = root.value?.getBoundingClientRect()
  // 下方展示區已亮起（正在看作品）時也算「在看作品」，手機上兩者會同時出現在畫面裡
  const sc = document.getElementById('showcase')
  if (sc && !sc.classList.contains('is-dim')) return false
  return !!r && r.top < window.innerHeight * 0.6 && r.bottom > window.innerHeight * 0.25
}
function tick() {
  if (!hovering.value && !document.hidden && total.value > 1 && inView()) next()
}
onMounted(() => {
  if (!reduced) timer = setInterval(tick, AUTOPLAY_MS)
})
onBeforeUnmount(() => clearInterval(timer))

// 在首頁最上方時，整組輪播縮小到能完整看見；往下捲（或點 WORK）到作品區時恢復原本大小
const fit = ref(1)
let fitBase = 1 // 停在最上方時的縮放比例
let fitRaf = 0
function measureFit() {
  const el = root.value
  if (!el || window.innerWidth <= 860) return (fitBase = 1)
  const top = el.getBoundingClientRect().top + window.scrollY // 在頁面上的位置（不受縮放影響）
  const avail = window.innerHeight - top - 14
  // 只算輪播本身（最上方時不顯示 VIEW PROJECTS，空間留給輪播）
  const h = el.querySelector('.carousel')?.offsetHeight || el.offsetHeight
  fitBase = Math.min(1, Math.max(0.55, avail / h))
}
function updateFit() {
  fitRaf = 0
  const el = root.value
  if (!el) return
  const header = document.querySelector('header.header')?.offsetHeight || 0
  const section = document.getElementById('works')
  const travel = Math.max(1, (section?.offsetTop || 0) - header) // 捲到作品區要走的距離
  const p = Math.min(1, Math.max(0, window.scrollY / travel))
  fit.value = fitBase + (1 - fitBase) * p
  progress.value = fitBase < 1 ? p : 1
}
const progress = ref(1) // 0 = 停在最上方，1 = 已到作品區
const onFitScroll = () => fitRaf || (fitRaf = requestAnimationFrame(updateFit))
const onFitResize = () => (measureFit(), updateFit())
onMounted(() => {
  onFitResize()
  window.addEventListener('scroll', onFitScroll, { passive: true })
  window.addEventListener('resize', onFitResize)
  // 圖片、字型載入後高度可能改變，再量一次
  window.addEventListener('load', onFitResize, { once: true })
  setTimeout(onFitResize, 600)
})
onBeforeUnmount(() => {
  window.removeEventListener('scroll', onFitScroll)
  window.removeEventListener('resize', onFitResize)
  cancelAnimationFrame(fitRaf)
})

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
</script>

<template>
  <div ref="root" class="works" :class="{ 'is-compact': progress < 0.5 }" :style="{ '--fit': fit, '--cta': progress }">
    <div
      class="carousel"
      tabindex="0"
      aria-roledescription="carousel"
      @mouseenter="hovering = true"
      @mouseleave="hovering = false"
      @keydown="onKey"
    >
      <button v-if="total > 1" class="arrow arrow--prev" aria-label="上一個作品" @click="prev">
        <img :src="asset('images/arrow-left.webp')" alt="" width="90" height="100" />
      </button>

      <div class="stage" @pointerdown="onPointerDown" @pointerup="onPointerUp" @pointercancel="startX = null">
        <TransitionGroup name="fade">
          <figure
            v-for="(w, i) in list"
            :key="w.id"
            class="slide"
            :class="{ 'is-active': offsetOf(i) === 0, 'is-side': Math.abs(offsetOf(i)) === 1 }"
            :style="{ '--d': offsetOf(i) }"
            :aria-hidden="offsetOf(i) !== 0"
            @click="onSlideClick(i)"
          >
            <img :src="asset(w.cover)" :alt="w.title" draggable="false" loading="lazy" />
            <figcaption class="slide__caption">
              <span>{{ w.title }}</span>
              <small v-if="w.year">{{ w.year }}</small>
            </figcaption>
            <span class="slide__frame" aria-hidden="true" :style="{ backgroundImage: `url(${asset('images/frame-gold.webp')})` }"></span>
          </figure>
        </TransitionGroup>
      </div>

      <button v-if="total > 1" class="arrow arrow--next" aria-label="下一個作品" @click="next">
        <img :src="asset('images/arrow-right.webp')" alt="" width="90" height="100" />
      </button>
    </div>

    <!-- 查看目前中間這個系列的所有作品 -->
    <div class="works__cta">
      <button class="cta" @click="emit('select', list[current])">{{ list[current].button || list[current].title }}</button>
    </div>
  </div>
</template>

<style scoped>
.works {
  --stage-w: min(1500px, 90vw);
  --slide-w: calc(var(--stage-w) * 0.526);
  transform: scale(var(--fit, 1));
  transform-origin: 50% 0;
}

.works.is-compact .works__cta {
  pointer-events: none;
}
/* 輪播下方的 VIEW PROJECTS 按鈕（首頁最上方時隱藏，往下捲時淡入） */
.works__cta {
  opacity: var(--cta, 1);
  display: flex;
  justify-content: center;
  margin-top: clamp(0.7rem, 1vw, 1.3rem);
}
.cta {
  --cut: clamp(16px, 1.4vw, 26px);
  position: relative;
  flex-shrink: 0;
  display: inline-flex;
  align-items: center;
  gap: 0.7rem;
  padding: clamp(0.7rem, 0.9vw, 1rem) clamp(2.9rem, 5.4vw, 6rem);
  font-family: var(--f-display);
  font-size: clamp(0.95rem, 1.4vw, 1.5rem);
  letter-spacing: 0.16em;
  text-transform: none; /* 顯示系列名稱，照原樣（例如「其他banner」不轉大寫） */
  color: var(--c-gold-light);
  isolation: isolate;
  transition: color 0.3s;
}
.cta::before,
.cta::after {
  content: '';
  position: absolute;
  z-index: -1;
  clip-path: polygon(var(--cut) 0, calc(100% - var(--cut)) 0, 100% 50%, calc(100% - var(--cut)) 100%, var(--cut) 100%, 0 50%);
}
.cta::before {
  inset: 0;
  background: linear-gradient(90deg, var(--c-gold-dark), var(--c-gold-light), var(--c-gold-dark));
}
.cta::after {
  inset: 1px;
  background: linear-gradient(180deg, #1c1830, #0e0c1b);
  transition: background 0.3s;
}
.cta:hover::after {
  background: linear-gradient(180deg, #3a2f45, #1d1726);
}


/* 輪播 */
.carousel {
  position: relative;
  margin-top: clamp(0.2rem, 0.5vw, 0.6rem);
  outline: none;
}
.stage {
  position: relative;
  width: var(--stage-w);
  margin: 0 auto;
  aspect-ratio: 1500 / 225;
  touch-action: pan-y;
  user-select: none;
  /* 3D 景深：兩側作品往後推，靠透視自然縮小 */
  perspective: 1500px;
  perspective-origin: 50% 50%;
  transform-style: preserve-3d;
}

.slide {
  --abs: max(var(--d), calc(var(--d) * -1));
  --slide-ease: cubic-bezier(0.33, 0.9, 0.3, 1);
  position: absolute;
  left: 50%;
  top: 50%;
  width: var(--slide-w);
  aspect-ratio: 1200 / 313;
  margin: 0;
  cursor: pointer;
  transform: translate(-50%, -50%) translateX(calc(var(--d) * 64%)) translateZ(calc(var(--abs) * -320px))
    rotateY(calc(var(--d) * 14deg));
  z-index: calc(10 - var(--abs));
  opacity: 0;
  pointer-events: none;
  will-change: transform, opacity;
  transition:
    transform 0.85s var(--slide-ease),
    opacity 0.85s var(--slide-ease);
}
.slide.is-active,
.slide.is-side {
  opacity: 1;
  pointer-events: auto;
}
/* 兩側壓暗（用遮罩層而非 filter，動畫比較順） */
.slide::after {
  content: '';
  position: absolute;
  inset: 0;
  background: rgba(8, 7, 18, 0.5);
  opacity: 0;
  pointer-events: none;
  transition: opacity 0.85s var(--slide-ease);
}
.slide.is-side::after {
  opacity: 1;
}
.slide.is-side:hover::after {
  opacity: 0.45;
}
.slide img {
  width: 100%;
  height: 100%;
  object-fit: cover;
  box-shadow: 0 14px 40px rgba(0, 0, 0, 0.65);
}
.slide.is-side img {
  outline: 1px solid rgba(217, 183, 126, 0.35);
}

/* 金色外框（依框飾素材內框位置換算的外擴比例） */
.slide__frame {
  position: absolute;
  top: -8.9%;
  bottom: -10.3%;
  left: -2.2%;
  right: -1.9%;
  background: center / 100% 100% no-repeat;
  pointer-events: none;
  opacity: 0;
  transition: opacity 0.6s;
}
.slide.is-active .slide__frame {
  opacity: 1;
}

.slide__caption {
  position: absolute;
  left: 0;
  right: 0;
  bottom: 0;
  display: flex;
  justify-content: space-between;
  align-items: baseline;
  padding: 2.2rem 1.4rem 0.8rem;
  background: linear-gradient(transparent, rgba(6, 5, 14, 0.85));
  font-family: var(--f-display);
  font-size: 0.85rem;
  letter-spacing: 0.1em;
  color: var(--c-gold-light);
  opacity: 0;
  transform: translateY(6px);
  transition: opacity 0.35s, transform 0.35s var(--ease);
}
.slide__caption small {
  color: var(--c-text-dim);
}
.slide.is-active:hover .slide__caption {
  opacity: 1;
  transform: none;
}

.empty {
  position: absolute;
  inset: 0;
  display: grid;
  place-items: center;
  margin: 0;
  color: var(--c-text-dim);
}

.fade-enter-from,
.fade-leave-to {
  opacity: 0 !important;
}
.fade-leave-active {
  position: absolute;
}

/* 左右箭頭：壓在中間作品左右邊框的菱形上 */
.arrow {
  position: absolute;
  top: 50%;
  z-index: 20;
  width: clamp(44px, 3.6vw, 60px);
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
  left: calc(50% - var(--slide-w) / 2);
}
.arrow--next {
  left: calc(50% + var(--slide-w) / 2);
}
.arrow--prev:hover {
  transform: translate(calc(-50% - 3px), -50%);
}
.arrow--next:hover {
  transform: translate(calc(-50% + 3px), -50%);
}

@media (max-width: 860px) {
  .works {
    --stage-w: 100vw;
    --slide-w: 84vw;
  }
  .stage {
    aspect-ratio: auto;
    height: calc(84vw * 196 / 778 + 24px);
  }
  .slide.is-side::after {
    background: rgba(8, 7, 18, 0.65);
  }
  .arrow {
    width: 36px;
  }
}
/* 手機：不顯示 VIEW PROJECTS，下方展示區直接往上接 */
@media (max-width: 860px) {
  .works__cta {
    display: none;
  }
}
/* 手機／觸控：點一下中間那張不要跳出下方的名稱陰影條 */
@media (max-width: 860px), (hover: none) {
  .slide__caption {
    display: none;
  }
}
</style>
