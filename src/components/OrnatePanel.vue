<script setup>
// 金框面板：雙層細框。as 可指定外層標籤（例如 form、aside）
defineProps({
  as: { type: String, default: 'div' },
  title: { type: String, default: '' },
})
</script>

<template>
  <component :is="as" class="panel">
    <h3 v-if="title" class="panel__title">{{ title }}</h3>
    <slot />
  </component>
</template>

<style scoped>
.panel {
  position: relative;
  padding: clamp(1.6rem, 3vw, 2.8rem);
  background: linear-gradient(180deg, rgba(20, 17, 38, 0.88), rgba(10, 9, 22, 0.92));
  border: 1px solid rgba(217, 183, 126, 0.35);
  box-shadow:
    inset 0 0 0 5px rgba(10, 9, 22, 0.9),
    inset 0 0 0 6px rgba(217, 183, 126, 0.18),
    0 30px 60px rgba(0, 0, 0, 0.55);
  backdrop-filter: blur(4px);
}
.panel__title {
  margin: 0 0 1.4rem;
  padding-bottom: 0.9rem;
  font-family: var(--f-display);
  font-weight: 500;
  font-size: 1.05rem;
  letter-spacing: 0.22em;
  text-transform: uppercase;
  color: var(--c-gold-light);
  border-bottom: 1px solid;
  border-image: linear-gradient(90deg, var(--c-gold), transparent) 1;
}
</style>
