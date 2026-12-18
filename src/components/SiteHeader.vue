<script setup>
import { ref, onMounted, onBeforeUnmount } from 'vue'
import { useRouter, useRoute } from 'vue-router'
import { asset } from '../utils'

const links = [
  { to: '/', label: 'Home' },
  { to: '/about', label: 'About' },
  { to: '/contact', label: 'Contact' },
]

const router = useRouter()
const route = useRoute()
const scrolled = ref(false)
const menuOpen = ref(false)

const onScroll = () => (scrolled.value = window.scrollY > 40)
onMounted(() => {
  onScroll()
  window.addEventListener('scroll', onScroll, { passive: true })
})
onBeforeUnmount(() => window.removeEventListener('scroll', onScroll))

// VIEW PROJECTS：第一次按捲到作品區，已經在作品區時再按一次回到頂端
async function viewProjects() {
  menuOpen.value = false
  if (route.path !== '/') await router.push('/')
  requestAnimationFrame(() => {
    const works = document.getElementById('works')
    if (!works) return
    const header = parseFloat(getComputedStyle(document.documentElement).getPropertyValue('--header-h')) || 76
    const atWorks = works.getBoundingClientRect().top <= header + 20
    if (atWorks) window.scrollTo({ top: 0, behavior: 'smooth' })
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
      <RouterLink v-for="l in links" :key="l.to" :to="l.to" class="nav__link" @click="menuOpen = false">
        {{ l.label }}
      </RouterLink>
    </nav>

    <button class="cta" @click="viewProjects">
      <span>View Projects</span>
      <svg viewBox="0 0 12 12" width="11" height="11" aria-hidden="true"><path d="M6 0 7.4 4.6 12 6 7.4 7.4 6 12 4.6 7.4 0 6 4.6 4.6Z" fill="currentColor" /></svg>
    </button>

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
.nav__link.router-link-exact-active {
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
.nav__link.router-link-exact-active::before {
  opacity: 1;
  transform: translateX(-50%) scaleX(1);
}
.nav__link.router-link-exact-active::after {
  opacity: 1;
}

/* CTA：拉長六角形外框 */
.cta {
  --cut: 16px;
  position: relative;
  flex-shrink: 0;
  display: inline-flex;
  align-items: center;
  gap: 0.7rem;
  padding: 0.75rem 1.9rem;
  font-family: var(--f-display);
  font-size: 0.8rem;
  letter-spacing: 0.12em;
  text-transform: uppercase;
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
.cta svg {
  filter: drop-shadow(0 0 4px rgba(243, 210, 150, 0.8));
}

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

@media (max-width: 1080px) {
  .cta {
    display: none;
  }
}
@media (max-width: 860px) {
  .burger {
    display: flex;
  }
  .nav {
    position: fixed;
    inset: var(--header-h) 0 auto;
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
</style>
