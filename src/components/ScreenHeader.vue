<script setup lang="ts">
import { onBeforeUnmount, onMounted, ref } from 'vue'
import { formatClock } from '@/utils/format'

const currentTime = ref(formatClock(new Date()))
let timer: number | undefined

onMounted(() => {
  timer = window.setInterval(() => {
    currentTime.value = formatClock(new Date())
  }, 1000)
})

onBeforeUnmount(() => {
  if (timer) {
    window.clearInterval(timer)
  }
})
</script>

<template>
  <header class="screen-header">
    <div class="screen-header__side screen-header__side--left">
      <span class="screen-header__badge">OPEN SOURCE</span>
      <span class="screen-header__desc">Teaching Dashboard Demo</span>
    </div>

    <div class="screen-header__center">
      <h1 class="screen-header__title" data-testid="screen-title">如意数据大屏 RuyiBigScreen</h1>
      <p class="screen-header__subtitle">Vue 3 · ECharts · Mock Data · Modular Architecture</p>
    </div>

    <div class="screen-header__side screen-header__side--right">
      <span class="screen-header__time" data-testid="screen-time">{{ currentTime }}</span>
    </div>
  </header>
</template>

<style scoped>
.screen-header {
  height: 88px;
  display: grid;
  grid-template-columns: 1fr auto 1fr;
  align-items: center;
  padding: 0 24px;
  background:
    linear-gradient(180deg, rgb(0 120 255 / 18%), transparent),
    url("data:image/svg+xml,%3Csvg width='1200' height='88' xmlns='http://www.w3.org/2000/svg'%3E%3Cpath d='M0 70 Q600 10 1200 70' fill='none' stroke='%2300c6ff' stroke-opacity='0.35' stroke-width='2'/%3E%3C/svg%3E")
      center bottom / 100% 100% no-repeat;
  border-bottom: 1px solid rgb(0 198 255 / 22%);
}

.screen-header__side {
  display: flex;
  align-items: center;
  gap: 12px;
  font-size: 13px;
  color: #8fb6d9;
}

.screen-header__side--right {
  justify-content: flex-end;
}

.screen-header__badge {
  padding: 4px 10px;
  border-radius: 999px;
  border: 1px solid rgb(0 255 200 / 35%);
  color: #00ffd0;
  font-size: 11px;
  letter-spacing: 1px;
}

.screen-header__center {
  text-align: center;
}

.screen-header__title {
  margin: 0;
  font-size: 34px;
  font-weight: 700;
  letter-spacing: 3px;
  background: linear-gradient(90deg, #8fe8ff, #ffffff, #00ffd0);
  background-clip: text;
  -webkit-text-fill-color: transparent;
  text-shadow: 0 0 18px rgb(0 198 255 / 35%);
}

.screen-header__subtitle {
  margin: 6px 0 0;
  font-size: 12px;
  color: #7aaed4;
  letter-spacing: 1px;
}

.screen-header__time {
  font-size: 22px;
  font-weight: 600;
  color: #c8efff;
  font-variant-numeric: tabular-nums;
  text-shadow: 0 0 10px rgb(0 198 255 / 35%);
}
</style>
