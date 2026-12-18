<script setup>
import HeroSection from '../components/HeroSection.vue'
import SectionTitle from '../components/SectionTitle.vue'
import { ref, nextTick } from 'vue'
import WorksCarousel from '../components/WorksCarousel.vue'
import ProjectShowcase from '../components/ProjectShowcase.vue'
import { works } from '../data/works'
import { asset } from '../utils'

// 下方展示區目前顯示的專案（預設第一個）
const selected = ref(works[0])

// 點上方輪播中間的作品：切換專案並捲到展示區
async function onSelect(work) {
  selected.value = work
  await nextTick()
  document.getElementById('showcase')?.scrollIntoView({ behavior: 'smooth' })
}
</script>

<template>
  <div class="home" :style="{ '--sky': `url(${asset('images/bg-sky-castle.jpg')})` }">
    <HeroSection />

    <section id="works" class="works-section">
      <SectionTitle text="Selected Works" />
      <WorksCarousel @select="onSelect" />
    </section>

    <!-- 專案展示區：點上方作品後顯示該專案的所有 banner -->
    <section id="showcase" class="showcase-section" aria-label="作品展示">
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
  padding: clamp(0.6rem, 1vw, 1.1rem) 0 clamp(3rem, 5vw, 5rem);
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
  /* 捲動停下時，展示區上方留出導覽列高度 */
  scroll-margin-top: calc(var(--header-h) + 1.5rem);
  padding: clamp(1rem, 3vw, 3rem) 0 clamp(3rem, 6vw, 6rem);
  overflow-x: clip;
}
</style>
