<script setup>
import SectionTitle from '../components/SectionTitle.vue'
import OrnatePanel from '../components/OrnatePanel.vue'
import { asset } from '../utils'

// 專業技能（以平面、網頁美術設計為主）
const skills = [
  { label: '視覺設計', items: ['Photoshop', 'Illustrator'] },
  { label: 'UI 設計', items: ['Figma'] },
  { label: '網頁切版', items: ['HTML', 'CSS3 Flex 排版', 'JavaScript'] },
  { label: '響應式設計', items: ['RWD 響應式網頁'] },
  { label: 'AI 輔助', items: ['ChatGPT', 'Claude'] },
]

// 工作經驗（由新到舊）
const experience = [
  {
    title: '網頁設計師',
    company: '一階廣告製作股份有限公司',
    note: '駐點：遊戲橘子',
    role: '網頁設計師',
    location: '台北市內湖區',
    period: '2018/4 – 2026/4',
    duration: '8年1個月',
  },
  {
    title: '平面設計師',
    company: '塡舜國際文化事業股份有限公司',
    role: '平面設計 / 美編',
    location: '台北市中正區',
    period: '2016/4 – 2017/6',
    duration: '1年3個月',
  },
]

// 學歷（由新到舊）
const education = [
  { school: '銘傳大學', dept: '商業設計系', degree: '碩士畢業', period: '2013/9 – 2015/6' },
  { school: '清雲技術學院', dept: '國際貿易科', degree: '二專畢業', period: '1999/9 – 2002/7' },
  { school: '啟英工家', dept: '美工科', degree: '高職畢業', period: '1994/9 – 1997/7' },
]
</script>

<template>
  <section class="about" :style="{ '--sky': `url(${asset('images/bg-sky-castle.jpg')})` }">
    <header class="about__head">
      <SectionTitle text="About" />
      <p class="about__sub">關於我 · About Me</p>
    </header>

    <!-- 兩欄對齊的 2×2 格：同一列的面板等高 -->
    <div class="about__body">
      <!-- 個人照片 -->
      <OrnatePanel as="aside" class="profile">
        <div class="medallion">
          <span class="medallion__ring" aria-hidden="true"></span>
          <img :src="asset('images/about-photo.jpg')" alt="John Wei 個人照片" width="185" height="186" />
        </div>
        <h2 class="profile__name">John Wei</h2>
        <p class="profile__role">Game Graphic Designer</p>
      </OrnatePanel>

      <!-- 工作經驗 -->
      <OrnatePanel class="exp" title="Experience · 工作經驗">
        <ol class="timeline">
          <li v-for="e in experience" :key="e.company" class="timeline__item">
            <div class="timeline__main">
              <h4 class="timeline__school">{{ e.title }}</h4>
              <p class="timeline__company">
                {{ e.company }}<span v-if="e.note" class="timeline__note">（{{ e.note }}）</span>
              </p>
              <p class="timeline__detail">{{ e.role }}<span class="sep" aria-hidden="true">◆</span>{{ e.location }}</p>
            </div>
            <div class="timeline__when">
              <time class="timeline__period">{{ e.period }}</time>
              <span class="timeline__duration">{{ e.duration }}</span>
            </div>
          </li>
        </ol>
      </OrnatePanel>

      <!-- 專業技能 -->
      <OrnatePanel class="skills" title="Skills · 專業技能">
        <dl class="skills__list">
          <div v-for="g in skills" :key="g.label" class="skills__group">
            <dt>{{ g.label }}</dt>
            <dd>
              <span v-for="item in g.items" :key="item" class="chip">{{ item }}</span>
            </dd>
          </div>
        </dl>
      </OrnatePanel>

      <!-- 學歷 -->
      <OrnatePanel class="edu" title="Education · 學歷">
        <ol class="timeline">
          <li v-for="e in education" :key="e.school" class="timeline__item">
            <div class="timeline__main">
              <h4 class="timeline__school">{{ e.school }}</h4>
              <p class="timeline__detail">{{ e.dept }}<span class="sep" aria-hidden="true">◆</span>{{ e.degree }}</p>
            </div>
            <time class="timeline__period">{{ e.period }}</time>
          </li>
        </ol>
      </OrnatePanel>
    </div>
  </section>
</template>

<style scoped>
.about {
  position: relative;
  isolation: isolate;
  min-height: 100vh;
  padding: calc(var(--header-h) + clamp(0.8rem, 1.6vw, 1.6rem)) clamp(1.25rem, 5vw, 5rem) clamp(4rem, 7vw, 7rem);
}
.about::before {
  content: '';
  position: absolute;
  inset: 0;
  z-index: -1;
  background:
    radial-gradient(ellipse 60% 50% at 50% 40%, rgba(60, 46, 110, 0.25), transparent 70%),
    linear-gradient(180deg, var(--c-bg) 0%, rgba(11, 10, 23, 0.72) 40%, rgba(11, 10, 23, 0.6) 75%, var(--c-bg) 100%),
    var(--sky) center bottom / cover no-repeat;
}

.about__head {
  text-align: center;
  margin-bottom: clamp(1rem, 1.8vw, 1.6rem);
}
.about__sub {
  margin: 0.9rem 0 0;
  font-size: 0.9rem;
  letter-spacing: 0.2em;
  color: var(--c-text-dim);
}

.about__body {
  display: grid;
  grid-template-columns: minmax(0, 5fr) minmax(0, 7fr);
  gap: clamp(1rem, 1.6vw, 1.5rem);
  max-width: 1180px;
  margin: 0 auto;
  align-items: stretch;
}

/* 個人照片：金框圓形徽章 */
.profile {
  display: flex;
  flex-direction: column;
  align-items: center;
  justify-content: center;
  text-align: center;
}
.medallion {
  position: relative;
  width: 200px;
  height: 200px;
  margin: 0.5rem 0 1.6rem;
}
.medallion img {
  position: absolute;
  inset: 12px;
  width: calc(100% - 24px);
  height: calc(100% - 24px);
  object-fit: cover;
  border-radius: 50%;
  border: 2px solid var(--c-gold);
  box-shadow: 0 0 0 4px rgba(10, 9, 22, 0.95), 0 0 24px rgba(217, 183, 126, 0.35);
}
.medallion__ring {
  position: absolute;
  inset: 0;
  border-radius: 50%;
  border: 1px solid rgba(217, 183, 126, 0.55);
}
.medallion__ring::before {
  content: '';
  position: absolute;
  inset: -10px;
  border-radius: 50%;
  border: 1px dashed rgba(217, 183, 126, 0.25);
  animation: spin 60s linear infinite;
}
.profile__name {
  margin: 0;
  font-family: var(--f-display);
  font-weight: 500;
  font-size: 1.6rem;
  letter-spacing: 0.16em;
  text-transform: uppercase;
  color: var(--c-gold-light);
}
.profile__role {
  margin: 0.5rem 0 0;
  font-family: var(--f-display);
  font-size: 0.72rem;
  letter-spacing: 0.26em;
  text-transform: uppercase;
  color: var(--c-text-dim);
}

/* 學歷列表 */
/* 專業技能 */
.skills__list {
  display: grid;
  gap: 0.85rem;
  margin: 0;
}
/* 類別與技能並排，節省高度 */
.skills__group {
  display: grid;
  grid-template-columns: 5.6em 1fr;
  align-items: baseline;
  gap: 0.8rem;
}
.skills__group dt {
  white-space: nowrap;
  font-size: 0.82rem;
  letter-spacing: 0.14em;
  color: var(--c-gold);
}
.skills__group dd {
  display: flex;
  flex-wrap: wrap;
  gap: 0.5rem;
  margin: 0;
}
.chip {
  padding: 0.25rem 0.75rem;
  font-size: 0.85rem;
  letter-spacing: 0.04em;
  color: var(--c-text);
  border: 1px solid rgba(217, 183, 126, 0.3);
  border-radius: 999px;
  background: rgba(8, 7, 18, 0.5);
}

.timeline {
  position: relative;
  list-style: none;
  margin: 0;
  padding: 0;
}
.timeline__item {
  position: relative;
  display: flex;
  align-items: flex-start;
  justify-content: space-between;
  gap: 1rem;
  padding: 1.1rem 0;
  border-bottom: 1px solid rgba(217, 183, 126, 0.12);
}
.timeline__item:first-child {
  padding-top: 0.2rem;
}
.timeline__item:last-child {
  border-bottom: 0;
  padding-bottom: 0.2rem;
}
.timeline__school {
  display: flex;
  align-items: center;
  flex-wrap: wrap;
  gap: 0.7rem;
  margin: 0;
  font-size: 1.15rem;
  font-weight: 400;
  letter-spacing: 0.08em;
  color: var(--c-text);
}
.timeline__company {
  margin: 0.45rem 0 0;
  font-size: 0.98rem;
  letter-spacing: 0.06em;
  color: var(--c-gold-light);
}
.timeline__note {
  display: inline-block;
  white-space: nowrap;
  font-size: 0.85rem;
}
.timeline__when {
  display: flex;
  flex-direction: column;
  align-items: flex-end;
  gap: 0.35rem;
  flex-shrink: 0;
}
.timeline__duration {
  font-size: 0.8rem;
  letter-spacing: 0.08em;
  color: var(--c-text-dim);
}
.timeline__detail {
  margin: 0.45rem 0 0;
  font-size: 0.92rem;
  letter-spacing: 0.06em;
  color: var(--c-text-dim);
}
.sep {
  margin: 0 0.6rem;
  font-size: 0.5rem;
  vertical-align: middle;
  color: var(--c-gold);
}
.timeline__period {
  flex-shrink: 0;
  padding-top: 0.2rem;
  font-family: var(--f-display);
  font-size: 0.85rem;
  letter-spacing: 0.08em;
  color: var(--c-gold);
}

@keyframes spin {
  to {
    transform: rotate(360deg);
  }
}

@media (max-width: 900px) {
  .about__body {
    grid-template-columns: 1fr;
  }
}
@media (max-width: 560px) {
  .timeline__item {
    flex-direction: column;
    gap: 0.35rem;
  }
  .timeline__when {
    order: -1;
    flex-direction: row;
    align-items: baseline;
    gap: 0.8rem;
  }
  .timeline__period {
    padding-top: 0;
    order: -1;
    font-size: 0.78rem;
  }
}
</style>
