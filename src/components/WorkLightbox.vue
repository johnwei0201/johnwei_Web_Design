<script setup>
import { watch, onBeforeUnmount } from 'vue'
import { asset } from '../utils'

const props = defineProps({ work: { type: Object, default: null } })
const emit = defineEmits(['close'])

const onKey = (e) => e.key === 'Escape' && emit('close')
watch(
  () => props.work,
  (w) => {
    document.body.style.overflow = w ? 'hidden' : ''
    w ? window.addEventListener('keydown', onKey) : window.removeEventListener('keydown', onKey)
  },
)
onBeforeUnmount(() => {
  document.body.style.overflow = ''
  window.removeEventListener('keydown', onKey)
})
</script>

<template>
  <Teleport to="body">
    <Transition name="lb">
      <div v-if="work" class="lb" role="dialog" aria-modal="true" :aria-label="work.title" @click.self="emit('close')">
        <figure class="lb__figure">
          <img :src="asset(work.image)" :alt="work.title" />
          <figcaption>
            <span>{{ work.title }}</span>
            <small>{{ work.year }}</small>
          </figcaption>
        </figure>
        <button class="lb__close" aria-label="關閉" @click="emit('close')">✕</button>
      </div>
    </Transition>
  </Teleport>
</template>

<style scoped>
.lb {
  position: fixed;
  inset: 0;
  z-index: 100;
  display: grid;
  place-items: center;
  padding: 4vw;
  background: rgba(5, 4, 12, 0.92);
  backdrop-filter: blur(6px);
}
.lb__figure {
  margin: 0;
  max-width: min(1600px, 100%);
}
.lb__figure img {
  max-height: 80vh;
  width: auto;
  margin: 0 auto;
  border: 1px solid var(--c-line);
  box-shadow: 0 20px 60px rgba(0, 0, 0, 0.8);
}
.lb__figure figcaption {
  display: flex;
  justify-content: space-between;
  margin-top: 1rem;
  font-family: var(--f-display);
  letter-spacing: 0.12em;
  color: var(--c-gold-light);
}
.lb__figure small {
  color: var(--c-text-dim);
}
.lb__close {
  position: absolute;
  top: 1.25rem;
  right: 1.5rem;
  width: 44px;
  height: 44px;
  font-size: 1.2rem;
  color: var(--c-gold-light);
  border: 1px solid var(--c-line);
  transition: background 0.3s;
}
.lb__close:hover {
  background: rgba(217, 183, 126, 0.15);
}
.lb-enter-active,
.lb-leave-active {
  transition: opacity 0.35s;
}
.lb-enter-from,
.lb-leave-to {
  opacity: 0;
}
</style>
