<script setup lang="ts">
import { computed, onMounted } from 'vue'
import BarRankingChart from '@/charts/BarRankingChart.vue'
import LineTrendChart from '@/charts/LineTrendChart.vue'
import MapOverviewChart from '@/charts/MapOverviewChart.vue'
import PieStatusChart from '@/charts/PieStatusChart.vue'
import RadarAbilityChart from '@/charts/RadarAbilityChart.vue'
import BasePanel from '@/components/BasePanel.vue'
import MetricCard from '@/components/MetricCard.vue'
import ScreenHeader from '@/components/ScreenHeader.vue'
import { useDashboardStore } from '@/stores/dashboardStore'

const store = useDashboardStore()

const dashboard = computed(() => store.data)
const metrics = computed(() => dashboard.value?.summary.metrics ?? [])
const trend = computed(() => dashboard.value?.trend ?? [])
const categories = computed(() => dashboard.value?.categories ?? [])
const ranking = computed(() => dashboard.value?.ranking ?? [])
const radarIndicators = computed(() => dashboard.value?.radar.indicators ?? [])
const radarSeries = computed(() => dashboard.value?.radar.series ?? [])
const activities = computed(() => dashboard.value?.activities ?? [])
const mapNodes = computed(() => dashboard.value?.mapNodes ?? [])

const levelClassMap = {
  info: 'activity-item--info',
  warning: 'activity-item--warning',
  error: 'activity-item--error',
  success: 'activity-item--success',
} as const

onMounted(() => {
  store.loadDashboard()
})
</script>

<template>
  <div class="dashboard">
    <ScreenHeader />

    <section v-if="store.loading" class="dashboard__status">数据加载中...</section>
    <section v-else-if="store.error" class="dashboard__status dashboard__status--error">
      {{ store.error }}
    </section>

    <template v-else-if="dashboard">
      <section class="dashboard__metrics">
        <MetricCard v-for="metric in metrics" :key="metric.key" :metric="metric" />
      </section>

      <section class="dashboard__main">
        <div class="dashboard__column dashboard__column--left">
          <BasePanel title="CPU / 内存趋势">
            <LineTrendChart :data="trend" />
          </BasePanel>
          <BasePanel title="机房主机分布">
            <PieStatusChart :data="categories" />
          </BasePanel>
        </div>

        <div class="dashboard__column dashboard__column--center">
          <BasePanel title="机房运行态势">
            <MapOverviewChart :data="mapNodes" />
          </BasePanel>
        </div>

        <div class="dashboard__column dashboard__column--right">
          <BasePanel title="CPU 使用率排名">
            <BarRankingChart :data="ranking" />
          </BasePanel>
          <BasePanel title="集群能力雷达">
            <RadarAbilityChart :indicators="radarIndicators" :series="radarSeries" />
          </BasePanel>
        </div>
      </section>

      <section class="dashboard__footer">
        <BasePanel title="监控告警 / 实时动态">
          <ul class="activity-list" data-testid="activity-list">
            <li
              v-for="item in activities"
              :key="item.id"
              class="activity-item"
              :class="levelClassMap[item.level]"
            >
              <span class="activity-item__time">{{ item.time }}</span>
              <span class="activity-item__level">{{ item.level.toUpperCase() }}</span>
              <span class="activity-item__message">{{ item.message }}</span>
            </li>
          </ul>
        </BasePanel>
      </section>
    </template>
  </div>
</template>

<style scoped>
.dashboard {
  width: 100%;
  height: 100%;
  padding: 0 20px 20px;
  box-sizing: border-box;
  display: flex;
  flex-direction: column;
  gap: 16px;
}

.dashboard__status {
  flex: 1;
  display: flex;
  align-items: center;
  justify-content: center;
  color: #8fe8ff;
  font-size: 18px;
}

.dashboard__status--error {
  color: #ff7b7b;
}

.dashboard__metrics {
  display: grid;
  grid-template-columns: repeat(4, 1fr);
  gap: 16px;
}

.dashboard__main {
  flex: 1;
  min-height: 0;
  display: grid;
  grid-template-columns: 420px 1fr 420px;
  gap: 16px;
}

.dashboard__column {
  display: flex;
  flex-direction: column;
  gap: 16px;
  min-height: 0;
}

.dashboard__column--left :deep(.base-panel:first-child),
.dashboard__column--right :deep(.base-panel:first-child) {
  flex: 1.1;
}

.dashboard__column--left :deep(.base-panel:last-child),
.dashboard__column--right :deep(.base-panel:last-child) {
  flex: 0.9;
}

.dashboard__column--center {
  min-height: 0;
}

.dashboard__footer {
  height: 180px;
  flex-shrink: 0;
}

.activity-list {
  list-style: none;
  margin: 0;
  padding: 0;
  height: 100%;
  overflow: hidden;
  display: grid;
  grid-template-columns: repeat(2, 1fr);
  gap: 8px 16px;
}

.activity-item {
  display: grid;
  grid-template-columns: 72px 64px 1fr;
  gap: 10px;
  align-items: center;
  padding: 8px 12px;
  border-radius: 6px;
  background: rgb(0 80 140 / 12%);
  border: 1px solid rgb(0 198 255 / 12%);
  font-size: 12px;
}

.activity-item__time {
  color: #7aaed4;
  font-variant-numeric: tabular-nums;
}

.activity-item__level {
  font-weight: 600;
  letter-spacing: 0.5px;
}

.activity-item--info .activity-item__level {
  color: #00c6ff;
}

.activity-item--success .activity-item__level {
  color: #00ffb3;
}

.activity-item--warning .activity-item__level {
  color: #ffb347;
}

.activity-item--error .activity-item__level {
  color: #ff7b7b;
}

.activity-item__message {
  color: #c8efff;
  white-space: nowrap;
  overflow: hidden;
  text-overflow: ellipsis;
}
</style>
