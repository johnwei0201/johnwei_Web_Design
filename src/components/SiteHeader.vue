<script setup>
import { ref, watch, nextTick, onMounted, onBeforeUnmount } from 'vue'
import { useRouter, useRoute } from 'vue-router'
import { asset } from '../utils'

const links = [
  { id: 'home', to: '/', label: 'Home' },
  { id: 'work', to: '/', label: 'Banner' },
  { id: 'webdesign', to: '/web-design', label: 'Web Design' },
  { id: 'about', to: '/about', label: 'About' },
  { id: 'contact', to: '/contact', label: 'Contact' },
]

const router = useRouter()
const route = useRoute()
const scrolled = ref(false)
const menuOpen = ref(false)
// 手機選單打開時，下面的頁面內容暫停接收觸控（iOS 上可捲動的區塊會搶走選單項目的點擊）
watch(menuOpen, (open) => document.documentElement.classList.toggle('menu-open', open))

// 在首頁時：作品區捲到畫面上半部就亮 WORK，否則亮 HOME
const inWorks = ref(false)
function updateSection() {
  const works = document.getElementById('works')
  inWorks.value = route.path === '/' && !!works && works.getBoundingClientRect().top <= window.innerHeight * 0.5
}
const onScroll = () => {
  scrolled.value = window.scrollY > 40
  updateSection()
}
watch(() => route.path, () => nextTick(updateSection))
onMounted(() => {
  onScroll()
  window.addEventListener('scroll', onScroll, { passive: true })
})
onBeforeUnmount(() => window.removeEventListener('scroll', onScroll))

function isActive(l) {
  if (l.id === 'home') return route.path === '/' && !inWorks.value
  if (l.id === 'work') return route.path === '/' && inWorks.value
  return route.path === l.to
}

// 從其他頁回到首頁，等畫面更新後再開始捲動
async function toHome() {
  if (route.path === '/') return
  await router.push('/')
  await nextTick()
  await new Promise((r) => requestAnimationFrame(r))
}

// HOME：回到首頁最上方（主視覺 + 作品選單這一屏）
async function goHome() {
  menuOpen.value = false
  await toHome()
  window.scrollTo({ top: 0, behavior: 'smooth' })
}

// WORK / HOME 都在首頁內捲動，所以不用一般的換頁連結
function onNavClick(e, l) {
  if (l.id === 'home') {
    e.preventDefault()
    goHome()
  } else if (l.id === 'work') {
    e.preventDefault()
    viewProjects() // 與右上角 VIEW PROJECTS 相同
  } else {
    menuOpen.value = false
  }
}

const headerH = () => parseFloat(getComputedStyle(document.documentElement).getPropertyValue('--header-h')) || 76

// BANNER：捲到選系列這一屏；已在這一屏時，等同點選中間那個系列（展示區 → 選系列 → 展示區 循環）
async function viewProjects() {
  menuOpen.value = false
  await toHome()
  requestAnimationFrame(() => {
    const works = document.getElementById('works')
    if (!works) return
    const header = headerH()
    // 已經停在作品選單 → 回到頂端；在上方或下方的展示區 → 回到作品選單
    const atWorks = Math.abs(works.getBoundingClientRect().top - header) <= 20
    // 已在選系列這一屏：等同按下 VIEW PROJECTS，進入中間那個系列的作品展示
    // （手機沒有 VIEW PROJECTS，選系列和作品同一屏，已在這裡就不動）
    if (atWorks) {
      // 等同點選中間那張（進入這個系列的作品展示）
      if (window.innerWidth > 860) document.querySelector('.carousel .slide.is-active')?.click()
    }
    else works.scrollIntoView({ behavior: 'smooth' })
  })
}
</script>

<template>
  <header class="header" :class="{ 'is-scrolled': scrolled, 'is-open': menuOpen }">
    <RouterLink to="/" class="brand" @click="menuOpen = false">
      <img :src="asset('images/logo-jw.webp')" alt="" class="brand__logo" width="60" height="56" />
      <span class="brand__divider" aria-hidden="true"></span>
      <span class="brand__text">
        <span class="brand__name">John Wei</span>
        <span class="brand__role">Game Graphic Designer</span>
      </span>
    </RouterLink>

    <nav class="nav" aria-label="主選單">
      <a
        v-for="l in links"
        :key="l.id"
        :href="`#${l.to}`"
        class="nav__link"
        :class="{ 'is-active': isActive(l) }"
        :aria-current="isActive(l) ? 'page' : undefined"
        @click="onNavClick($event, l)"
      >
        {{ l.label }}
      </a>
    </nav>

    <button class="burger" :aria-expanded="menuOpen" aria-label="開啟選單" @click="menuOpen = !menuOpen">
      <span></span><span></span><span></span>
    </button>
  </header>
</template>

<style scoped>
.header {
  position: fixed;
  inset: 0 0 auto;
  z-index: 50;
  height: var(--header-h);
  display: flex;
  align-items: center;
  gap: 2rem;
  padding: 0 clamp(1.25rem, 4.5vw, 4.75rem);
  background: linear-gradient(180deg, rgba(8, 7, 18, 0.75), rgba(8, 7, 18, 0.25));
  border-bottom: 1px solid rgba(217, 183, 126, 0.18);
  transition: background 0.4s var(--ease), backdrop-filter 0.4s;
}
.header.is-scrolled {
  background: rgba(9, 8, 20, 0.88);
  backdrop-filter: blur(8px);
}

/* Brand */
.brand {
  display: flex;
  align-items: center;
  gap: 0.9rem;
  flex-shrink: 0;
}
.brand__logo {
  width: 56px;
  height: auto;
  filter: drop-shadow(0 0 8px rgba(243, 200, 130, 0.35));
}
.brand__divider {
  width: 1px;
  height: 38px;
  background: linear-gradient(transparent, var(--c-line), transparent);
}
.brand__text {
  display: flex;
  flex-direction: column;
  line-height: 1.2;
}
.brand__name {
  font-family: var(--f-display);
  font-size: 1.3rem;
  letter-spacing: 0.14em;
  text-transform: uppercase;
  color: var(--c-gold-light);
}
.brand__role {
  font-family: var(--f-display);
  font-size: 0.6rem;
  letter-spacing: 0.24em;
  text-transform: uppercase;
  color: var(--c-text-dim);
}

/* Nav */
.nav {
  flex: 1;
  display: flex;
  justify-content: center;
  gap: clamp(1.5rem, 3.8vw, 4rem);
}
/* 桌機：選單固定在畫面正中間 */
@media (min-width: 861px) {
  .nav {
    position: absolute;
    left: 50%;
    transform: translateX(-50%);
  }
}
.nav__link {
  position: relative;
  font-family: var(--f-display);
  font-size: 0.85rem;
  letter-spacing: 0.14em;
  text-transform: uppercase;
  color: var(--c-text-dim);
  padding: 0.6rem 0;
  transition: color 0.3s;
}
.nav__link:hover {
  color: var(--c-text);
}
.nav__link.is-active {
  color: #fff;
  font-weight: 600;
}
/* 啟用中的底線與菱形 */
.nav__link::before,
.nav__link::after {
  content: '';
  position: absolute;
  left: 50%;
  opacity: 0;
  transition: opacity 0.3s, transform 0.4s var(--ease);
}
.nav__link::before {
  bottom: -0.55rem;
  width: 130px;
  height: 1px;
  background: linear-gradient(90deg, transparent, var(--c-gold), transparent);
  transform: translateX(-50%) scaleX(0.3);
}
.nav__link::after {
  bottom: calc(-0.55rem - 4px);
  width: 9px;
  height: 9px;
  background: var(--c-gold-light);
  box-shadow: 0 0 10px 2px rgba(243, 210, 150, 0.7);
  transform: translateX(-50%) rotate(45deg);
}
.nav__link.is-active::before {
  opacity: 1;
  transform: translateX(-50%) scaleX(1);
}
.nav__link.is-active::after {
  opacity: 1;
}

/* CTA：拉長六角形外框 */
/* Mobile */
.burger {
  display: none;
  width: 32px;
  height: 24px;
  flex-direction: column;
  justify-content: space-between;
  margin-left: auto;
}
.burger span {
  height: 1px;
  background: var(--c-gold-light);
  transition: transform 0.3s, opacity 0.3s;
}

@media (max-width: 860px) {
  .burger {
    display: flex;
  }
  .nav {
    position: fixed;
    inset: var(--header-h) 0 auto;
    /* 自己一個圖層，iOS 上確保疊在頁面內容（含可捲動區塊）之上 */
    will-change: transform, opacity;
    flex-direction: column;
    align-items: center;
    gap: 0;
    padding: 1rem 0 2rem;
    background: rgba(9, 8, 20, 0.96);
    border-bottom: 1px solid rgba(217, 183, 126, 0.2);
    transform: translateY(-8px);
    opacity: 0;
    pointer-events: none;
    transition: opacity 0.3s, transform 0.3s var(--ease);
  }
  .nav__link {
    padding: 1rem 0;
  }
  /* 手機選單：底線與菱形貼近文字（文字下方約 7px） */
  .nav__link::before {
    bottom: calc(1rem - 4px);
  }
  .nav__link::after {
    bottom: calc(1rem - 8px);
  }
  /* 選單打開時不用模糊效果：iOS 上帶模糊的選單列會讓往下展開的選單項目點不到 */
  .header.is-open {
    backdrop-filter: none;
    background: rgba(9, 8, 20, 0.96);
  }
  .is-open .nav {
    opacity: 1;
    transform: none;
    pointer-events: auto;
  }
  .is-open .burger span:nth-child(1) {
    transform: translateY(11.5px) rotate(45deg);
  }
  .is-open .burger span:nth-child(2) {
    opacity: 0;
  }
  .is-open .burger span:nth-child(3) {
    transform: translateY(-11.5px) rotate(-45deg);
  }
  .brand__logo {
    width: 44px;
  }
}
/* 中等寬度（平板橫放、小筆電）：選單置中會壓到左邊的 LOGO，改成靠右排 */
/* 選單文字不換行（WEB DESIGN 要在同一行） */
.nav__link {
  white-space: nowrap;
}
@media (min-width: 861px) and (max-width: 1279px) {
  .nav {
    position: static;
    transform: none;
    margin-left: auto;
  }
}
</style>
