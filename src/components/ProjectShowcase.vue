<script setup>
import { ref, computed, watch } from 'vue'
import { asset } from '../utils'
import WorkLightbox from './WorkLightbox.vue'

const props = defineProps({ work: { type: Object, required: true } })

const index = ref(0)
const lightbox = ref(null)
const images = computed(() => props.work.images?.length ? props.work.images : [props.work.cover])
const total = computed(() => images.value.length)

// 換專案時回到第一張
watch(() => props.work.id, () => (index.value = 0))

const go = (i) => (index.value = ((i % total.value) + total.value) % total.value)
const next = () => go(index.value + 1)
const prev = () => go(index.value - 1)

// 記下圖片比例，讓不同尺寸的 banner 都能放到最大、外框貼齊圖片
function onImgLoad(e) {
  const img = e.target
  img.style.setProperty('--r', img.naturalWidth / img.naturalHeight)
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
</script>

<template>
  <div class="showcase" tabindex="0" aria-roledescription="carousel" :aria-label="work.title" @keydown="onKey">
    <button v-if="total > 1" class="arrow arrow--prev" aria-label="上一張" @click="prev">
      <img :src="asset('images/arrow-left.webp')" alt="" width="90" height="100" />
    </button>

    <Transition name="swap" mode="out-in">
      <div :key="work.id" class="viewport" @pointerdown="onPointerDown" @pointerup="onPointerUp" @pointercancel="startX = null">
        <div class="track" :style="{ transform: `translateX(${-index * 100}%)` }">
          <figure
            v-for="(src, i) in images"
            :key="i + src"
            class="slide"
            :aria-hidden="i !== index"
          >
            <img :src="asset(src)" :alt="`${work.title}（${i + 1}/${total}）`" draggable="false" loading="lazy"
              @load="onImgLoad" @click="openLightbox(src)" />
          </figure>
        </div>
      </div>
    </Transition>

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
}

.showcase {
  --box-h: clamp(280px, min(38vw, 100svh - var(--header-h) - 7.5rem), 720px);
}
.viewport {
  height: var(--box-h);
  overflow: hidden;
  touch-action: pan-y;
  user-select: none;
}
.track {
  display: flex;
  height: 100%;
  transition: transform 0.75s cubic-bezier(0.33, 0.9, 0.3, 1);
}
.slide {
  flex: 0 0 100%;
  height: 100%;
  margin: 0;
  display: grid;
  place-items: center;
}
/* banner 尺寸不一，等比縮放到展示區內 */
.slide img {
  width: min(100%, calc(var(--box-h) * var(--r, 4)));
  height: auto;
  cursor: zoom-in;
  border: 1px solid rgba(217, 183, 126, 0.55);
  box-shadow:
    0 0 0 4px rgba(10, 8, 20, 0.6),
    0 0 0 5px rgba(217, 183, 126, 0.25),
    0 24px 60px rgba(0, 0, 0, 0.7);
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

/* 左右箭頭：在展示區外側 */
.arrow {
  position: absolute;
  top: calc(var(--box-h) / 2);
  z-index: 5;
  width: clamp(40px, 3.4vw, 58px);
  transform: translateY(-50%);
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
  right: calc(100% + clamp(8px, 1.4vw, 28px));
}
.arrow--next {
  left: calc(100% + clamp(8px, 1.4vw, 28px));
}
.arrow--prev:hover {
  transform: translate(-3px, -50%);
}
.arrow--next:hover {
  transform: translate(3px, -50%);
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
</style>
