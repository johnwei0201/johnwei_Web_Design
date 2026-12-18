<script setup>
import { reactive, ref } from 'vue'
import SectionTitle from '../components/SectionTitle.vue'
import OrnatePanel from '../components/OrnatePanel.vue'
import { asset } from '../utils'

// 表單透過 Formspree 寄到信箱（沿用舊網站的設定）
const FORM_ENDPOINT = 'https://formspree.io/f/xjgjpzpd'

const contacts = [
  { type: 'phone', label: 'Phone', value: '0920856621', href: 'tel:0920856621' },
  { type: 'mail', label: 'Email', value: 'add772@gmail.com', href: 'mailto:add772@gmail.com' },
  { type: 'home', label: 'Location', value: '新北市三重區' },
]

const form = reactive({ name: '', phone: '', email: '', message: '' })
const status = ref('idle') // idle | sending | success | error

async function submit() {
  status.value = 'sending'
  try {
    const res = await fetch(FORM_ENDPOINT, {
      method: 'POST',
      headers: { Accept: 'application/json', 'Content-Type': 'application/json' },
      body: JSON.stringify(form),
    })
    if (!res.ok) throw new Error(res.statusText)
    status.value = 'success'
    Object.assign(form, { name: '', phone: '', email: '', message: '' })
  } catch {
    status.value = 'error'
  }
}
</script>

<template>
  <section class="contact" :style="{ '--sky': `url(${asset('images/bg-sky-castle.jpg')})` }">
    <header class="contact__head">
      <SectionTitle text="Contact" />
      <p class="contact__sub">聯絡資訊 · Contact Information</p>
    </header>

    <div class="contact__body">
      <!-- 聯絡方式 -->
      <OrnatePanel as="aside" class="info" title="Get in Touch">
        <p class="info__lead">歡迎洽談遊戲視覺、活動 banner 與網頁設計合作。</p>

        <ul class="info__list">
          <li v-for="c in contacts" :key="c.type" class="info__item">
            <span class="info__icon" aria-hidden="true">
              <svg v-if="c.type === 'phone'" viewBox="0 0 24 24"><path d="M6.6 10.8a15.1 15.1 0 0 0 6.6 6.6l2.2-2.2a1 1 0 0 1 1-.25 11.4 11.4 0 0 0 3.6.57 1 1 0 0 1 1 1V20a1 1 0 0 1-1 1A17 17 0 0 1 3 4a1 1 0 0 1 1-1h3.5a1 1 0 0 1 1 1c0 1.25.2 2.45.57 3.57a1 1 0 0 1-.25 1z" /></svg>
              <svg v-else-if="c.type === 'mail'" viewBox="0 0 24 24"><path d="M3 5h18a1 1 0 0 1 1 1v12a1 1 0 0 1-1 1H3a1 1 0 0 1-1-1V6a1 1 0 0 1 1-1zm1 2.3V17h16V7.3l-8 5.3zM5.3 7 12 11.4 18.7 7z" /></svg>
              <svg v-else viewBox="0 0 24 24"><path d="M12 3 2 11h3v9h5v-6h4v6h5v-9h3zm0 2.6 5 4V18h-1v-6H8v6H7V9.6z" /></svg>
            </span>
            <span class="info__text">
              <small>{{ c.label }}</small>
              <a v-if="c.href" :href="c.href">{{ c.value }}</a>
              <span v-else>{{ c.value }}</span>
            </span>
          </li>
        </ul>
      </OrnatePanel>

      <!-- 聯絡表單 -->
      <OrnatePanel as="form" class="form" title="Send a Message" @submit.prevent="submit">

        <div class="form__row">
          <label class="field">
            <span>聯絡人姓名</span>
            <input v-model.trim="form.name" name="name" type="text" required autocomplete="name" />
          </label>
          <label class="field">
            <span>聯絡人電話</span>
            <input v-model.trim="form.phone" name="phone" type="tel" autocomplete="tel" />
          </label>
        </div>
        <label class="field">
          <span>您的 Email</span>
          <input v-model.trim="form.email" name="email" type="email" required autocomplete="email" />
        </label>
        <label class="field">
          <span>聯絡內容</span>
          <textarea v-model.trim="form.message" name="message" rows="6" required></textarea>
        </label>

        <div class="form__foot">
          <button class="submit" type="submit" :disabled="status === 'sending'">
            {{ status === 'sending' ? 'Sending…' : 'Send Message' }}
          </button>
          <p class="form__status" :class="`is-${status}`" role="status" aria-live="polite">
            <template v-if="status === 'success'">訊息已送出，感謝您的來信！</template>
            <template v-else-if="status === 'error'">送出失敗，請稍後再試或直接來信。</template>
          </p>
        </div>
      </OrnatePanel>
    </div>
  </section>
</template>

<style scoped>
.contact {
  position: relative;
  isolation: isolate;
  min-height: 100vh;
  padding: calc(var(--header-h) + clamp(0.8rem, 1.6vw, 1.6rem)) clamp(1.25rem, 5vw, 5rem) clamp(4rem, 7vw, 7rem);
}
.contact::before {
  content: '';
  position: absolute;
  inset: 0;
  z-index: -1;
  background:
    radial-gradient(ellipse 60% 50% at 50% 40%, rgba(60, 46, 110, 0.25), transparent 70%),
    linear-gradient(180deg, var(--c-bg) 0%, rgba(11, 10, 23, 0.72) 40%, rgba(11, 10, 23, 0.6) 75%, var(--c-bg) 100%),
    var(--sky) center bottom / cover no-repeat;
}

.contact__head {
  text-align: center;
  margin-bottom: clamp(1rem, 1.8vw, 1.6rem);
}
.contact__sub {
  margin: 0.9rem 0 0;
  font-size: 0.9rem;
  letter-spacing: 0.2em;
  color: var(--c-text-dim);
}

.contact__body {
  display: grid;
  grid-template-columns: minmax(0, 5fr) minmax(0, 7fr);
  gap: clamp(1.5rem, 3vw, 3rem);
  max-width: 1180px;
  margin: 0 auto;
  /* 左右面板等高 */
  align-items: stretch;
}

/* 聯絡方式 */
.info {
  display: flex;
  flex-direction: column;
}
.info__lead {
  margin: 0 0 1.8rem;
  line-height: 1.8;
  color: var(--c-text-dim);
}
.info__list {
  flex: 1;
  list-style: none;
  margin: 0;
  padding: clamp(0.4rem, 1vw, 1rem) 0 0;
  display: flex;
  flex-direction: column;
  justify-content: flex-start;
  gap: clamp(1.4rem, 2.2vw, 2.4rem);
}
.info__item {
  display: flex;
  align-items: center;
  gap: 1.2rem;
}
.info__icon {
  position: relative;
  flex-shrink: 0;
  display: grid;
  place-items: center;
  width: 40px;
  height: 40px;
  border: 1px solid rgba(217, 183, 126, 0.4);
  border-radius: 50%;
}
.info__icon svg {
  position: relative;
  width: 18px;
  height: 18px;
  fill: var(--c-gold-light);
}
.info__text {
  display: flex;
  flex-direction: column;
  gap: 0.2rem;
  min-width: 0;
}
.info__text small {
  font-family: var(--f-display);
  font-size: 0.68rem;
  letter-spacing: 0.22em;
  text-transform: uppercase;
  color: var(--c-gold);
}
.info__text a,
.info__text span {
  font-size: 1.05rem;
  letter-spacing: 0.05em;
  color: var(--c-text);
  overflow-wrap: anywhere;
}
.info__text a {
  transition: color 0.3s;
}
.info__text a:hover {
  color: var(--c-gold-light);
}

/* 表單 */
.form {
  display: grid;
  gap: 1.15rem;
}
.form__row {
  display: grid;
  grid-template-columns: 1fr 1fr;
  gap: 1.15rem;
}
.field {
  display: grid;
  gap: 0.45rem;
}
.field > span {
  font-size: 0.82rem;
  letter-spacing: 0.12em;
  color: var(--c-text-dim);
}
.field input,
.field textarea {
  width: 100%;
  padding: 0.8rem 1rem;
  font: inherit;
  font-size: 0.95rem;
  color: var(--c-text);
  background: rgba(8, 7, 18, 0.75);
  border: 1px solid rgba(217, 183, 126, 0.28);
  border-radius: 2px;
  outline: none;
  resize: vertical;
  transition: border-color 0.3s, box-shadow 0.3s, background 0.3s;
}
.field input:hover,
.field textarea:hover {
  border-color: rgba(217, 183, 126, 0.5);
}
.field input:focus,
.field textarea:focus {
  border-color: var(--c-gold);
  background: rgba(18, 14, 34, 0.9);
  box-shadow: 0 0 0 3px rgba(217, 183, 126, 0.12), 0 0 16px rgba(217, 183, 126, 0.2);
}

.form__foot {
  display: flex;
  flex-direction: column;
  align-items: center;
  gap: 0.6rem;
  margin-top: 0.6rem;
}
.form__status {
  margin: 0;
  min-height: 1.4em;
  font-size: 0.9rem;
  text-align: center;
}
.form__status.is-success {
  color: var(--c-gold-light);
}
.form__status.is-error {
  color: #e59a9a;
}

/* 送出按鈕：純文字，滑過時底線由中間展開 */
.submit {
  position: relative;
  display: inline-flex;
  align-items: center;
  gap: 0.7rem;
  padding: 0.6rem 0.4rem;
  font-family: var(--f-display);
  font-size: 0.9rem;
  font-weight: 500;
  letter-spacing: 0.22em;
  text-transform: uppercase;
  color: var(--c-gold-light);
  transition: color 0.3s, text-shadow 0.3s;
}
.submit::after {
  content: '';
  position: absolute;
  left: 0;
  right: 0;
  bottom: 0.2rem;
  height: 1px;
  background: linear-gradient(90deg, transparent, var(--c-gold), transparent);
  transform: scaleX(0.35);
  transition: transform 0.4s var(--ease);
}
.submit:hover:not(:disabled) {
  color: #fff;
  text-shadow: 0 0 12px rgba(243, 210, 150, 0.6);
}
.submit:hover:not(:disabled)::after {
  transform: scaleX(1);
}
.submit:disabled {
  opacity: 0.6;
  cursor: wait;
}

@media (max-width: 900px) {
  .contact__body {
    grid-template-columns: 1fr;
  }
}
@media (max-width: 560px) {
  .form__row {
    grid-template-columns: 1fr;
  }
}
</style>
