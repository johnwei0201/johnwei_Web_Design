<script setup>
defineProps({ text: { type: String, required: true } })
</script>

<template>
  <h2 class="title">
    <span class="title__line title__line--l" aria-hidden="true"><i></i></span>
    <span class="title__text">{{ text }}</span>
    <span class="title__line title__line--r" aria-hidden="true"><i></i></span>
  </h2>
</template>

<style scoped>
.title {
  display: flex;
  align-items: center;
  justify-content: center;
  gap: 1.4rem;
  margin: 0;
  font-family: var(--f-display);
  font-weight: 400;
  font-size: clamp(0.95rem, 1.2vw, 1.3rem);
  letter-spacing: 0.32em;
  text-transform: uppercase;
  color: var(--c-gold-light);
  text-shadow: 0 0 18px rgba(243, 210, 150, 0.35);
}
.title__text {
  /* 讓字距在視覺上置中 */
  margin-right: -0.32em;
}
.title__line {
  position: relative;
  width: clamp(80px, 16vw, 240px);
  height: 1px;
}
.title__line--l {
  background: linear-gradient(90deg, transparent, var(--c-gold));
}
.title__line--r {
  background: linear-gradient(270deg, transparent, var(--c-gold));
}
/* 線端的菱形 */
.title__line i,
.title__line::after {
  position: absolute;
  top: 50%;
  width: 9px;
  height: 9px;
  transform: translateY(-50%) rotate(45deg);
}
.title__line i {
  border: 1px solid var(--c-gold);
  background: var(--c-bg);
}
.title__line::after {
  content: '';
  width: 4px;
  height: 4px;
  background: var(--c-gold-light);
  box-shadow: 0 0 6px var(--c-gold-light);
}
.title__line--l i {
  right: 6px;
}
.title__line--l::after {
  right: 8.5px;
}
.title__line--r i {
  left: 6px;
}
.title__line--r::after {
  left: 8.5px;
}
@media (max-width: 600px) {
  .title {
    gap: 0.8rem;
    letter-spacing: 0.2em;
  }
  .title__text {
    margin-right: -0.2em;
    white-space: nowrap;
  }
  .title__line {
    width: 48px;
  }
}
</style>
