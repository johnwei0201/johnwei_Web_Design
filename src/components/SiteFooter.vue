<template>
  <footer class="footer">
    <span class="footer__diamond" aria-hidden="true"></span>
    <p>© {{ new Date().getFullYear() }} John Wei · Game Graphic Designer</p>
  </footer>
</template>

<style scoped>
.footer {
  position: relative;
  padding: 2.5rem 1rem 2rem;
  text-align: center;
  font-family: var(--f-display);
  font-size: 0.75rem;
  letter-spacing: 0.16em;
  color: var(--c-text-dim);
  background: var(--c-bg-deep);
  border-top: 1px solid rgba(217, 183, 126, 0.2);
}
.footer p {
  margin: 0;
}
.footer__diamond {
  position: absolute;
  top: -5px;
  left: 50%;
  width: 9px;
  height: 9px;
  background: var(--c-gold);
  transform: translateX(-50%) rotate(45deg);
}
</style>
