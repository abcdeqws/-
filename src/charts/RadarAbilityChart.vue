<script setup lang="ts">
import * as echarts from 'echarts'
import { onBeforeUnmount, onMounted, ref, watch } from 'vue'
import type { RadarIndicator, RadarSeries } from '@/types/dashboard'

const props = defineProps<{
  indicators: RadarIndicator[]
  series: RadarSeries[]
}>()

const chartRef = ref<HTMLDivElement>()
let chart: echarts.ECharts | null = null

function renderChart() {
  if (!chart) return

  chart.setOption({
    tooltip: {},
    legend: {
      bottom: 0,
      textStyle: { color: '#8fb6d9' },
    },
    radar: {
      center: ['50%', '48%'],
      radius: '62%',
      indicator: props.indicators,
      axisName: { color: '#8fb6d9' },
      splitLine: { lineStyle: { color: 'rgba(0, 198, 255, 0.15)' } },
      splitArea: {
        areaStyle: {
          color: ['rgba(0, 120, 255, 0.04)', 'rgba(0, 120, 255, 0.08)'],
        },
      },
      axisLine: { lineStyle: { color: 'rgba(0, 198, 255, 0.25)' } },
    },
    series: [
      {
        type: 'radar',
        data: props.series.map((item, index) => ({
          name: item.name,
          value: item.value,
          areaStyle: {
            color: index === 0 ? 'rgba(0, 198, 255, 0.25)' : 'rgba(0, 255, 208, 0.12)',
          },
          lineStyle: {
            color: index === 0 ? '#00c6ff' : '#00ffd0',
          },
          itemStyle: {
            color: index === 0 ? '#00c6ff' : '#00ffd0',
          },
        })),
      },
    ],
  })
}

function handleResize() {
  chart?.resize()
}

onMounted(() => {
  if (!chartRef.value) return
  chart = echarts.init(chartRef.value)
  renderChart()
  window.addEventListener('resize', handleResize)
})

watch(
  () => [props.indicators, props.series],
  () => renderChart(),
  { deep: true },
)

onBeforeUnmount(() => {
  window.removeEventListener('resize', handleResize)
  chart?.dispose()
  chart = null
})
</script>

<template>
  <div ref="chartRef" class="chart-container" data-testid="radar-ability-chart"></div>
</template>

<style scoped>
.chart-container {
  width: 100%;
  height: 100%;
  min-height: 260px;
}
</style>
