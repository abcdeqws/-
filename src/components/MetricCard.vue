<script setup lang="ts">
import { computed } from 'vue'
import type { MetricItem } from '@/types/dashboard'
import { formatNumber, formatPercent } from '@/utils/format'

const props = defineProps<{
  metric: MetricItem
}>()

const trendClass = computed(() => ({
  up: props.metric.trend >= 0,
  down: props.metric.trend < 0,
}))

const iconClass = computed(() => `metric-card__icon--${props.metric.icon}`)
</script>

<template>
  <article class="metric-card" :data-testid="`metric-${metric.key}`">
    <div class="metric-card__icon" :class="iconClass"></div>
    <div class="metric-card__content">
      <p class="metric-card__label">{{ metric.label }}</p>
      <p class="metric-card__value">
        {{ formatNumber(metric.value, metric.unit === '%' ? 1 : 0) }}
        <span class="metric-card__unit">{{ metric.unit }}</span>
      </p>
      <p class="metric-card__trend" :class="trendClass">
        {{ formatPercent(metric.trend) }}
      </p>
    </div>
  </article>
</template>

<style scoped>
.metric-card {
  display: flex;
  align-items: center;
  gap: 14px;
  padding: 14px 16px;
  background: linear-gradient(135deg, rgb(0 120 255 / 12%), rgb(0 255 200 / 6%));
  border: 1px solid rgb(0 198 255 / 24%);
  border-radius: 8px;
  box-shadow: inset 0 0 16px rgb(0 180 255 / 6%);
}

.metric-card__icon {
  width: 46px;
  height: 46px;
  border-radius: 10px;
  background: linear-gradient(135deg, #00c6ff, #0078ff);
  position: relative;
  flex-shrink: 0;
}

.metric-card__icon::after {
  content: '';
  position: absolute;
  inset: 10px;
  border-radius: 50%;
  border: 2px solid rgb(255 255 255 / 70%);
}

.metric-card__icon--cpu {
  background: linear-gradient(135deg, #00ffd0, #00a8ff);
}

.metric-card__icon--disk {
  background: linear-gradient(135deg, #7c5cff, #00c6ff);
}

.metric-card__icon--hosts {
  background: linear-gradient(135deg, #00c6ff, #0078ff);
}

.metric-card__icon--orders {
  background: linear-gradient(135deg, #00ffd0, #00a8ff);
}

.metric-card__icon--users {
  background: linear-gradient(135deg, #7c5cff, #00c6ff);
}

.metric-card__icon--health {
  background: linear-gradient(135deg, #00ff9d, #00b4ff);
}

.metric-card__label {
  margin: 0;
  font-size: 13px;
  color: #8fb6d9;
}

.metric-card__value {
  margin: 4px 0 2px;
  font-size: 24px;
  font-weight: 700;
  color: #e8f7ff;
  line-height: 1.1;
}

.metric-card__unit {
  margin-left: 4px;
  font-size: 12px;
  font-weight: 400;
  color: #7ecfff;
}

.metric-card__trend {
  margin: 0;
  font-size: 12px;
}

.metric-card__trend.up {
  color: #00ffb3;
}

.metric-card__trend.down {
  color: #ff7b7b;
}
</style>
