<script setup lang="ts">
import * as echarts from 'echarts'
import { onBeforeUnmount, onMounted, ref, watch } from 'vue'
import type { CategoryItem } from '@/types/dashboard'

const props = defineProps<{
  data: CategoryItem[]
}>()

const chartRef = ref<HTMLDivElement>()
let chart: echarts.ECharts | null = null

function renderChart() {
  if (!chart) return

  chart.setOption({
    tooltip: { trigger: 'item' },
    legend: {
      orient: 'vertical',
      right: 0,
      top: 'center',
      textStyle: { color: '#8fb6d9', fontSize: 11 },
    },
    color: ['#00c6ff', '#00ffd0', '#7c5cff', '#ffb347', '#ff6b9d', '#4ecdc4'],
    series: [
      {
        type: 'pie',
        radius: ['42%', '68%'],
        center: ['38%', '50%'],
        label: { color: '#c8efff', fontSize: 11 },
        labelLine: { lineStyle: { color: '#4a7ea8' } },
        itemStyle: {
          borderColor: '#041428',
          borderWidth: 2,
        },
        data: props.data.map((item) => ({
          name: item.name,
          value: item.value,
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
  () => props.data,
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
  <div ref="chartRef" class="chart-container" data-testid="pie-status-chart"></div>
</template>

<style scoped>
.chart-container {
  width: 100%;
  height: 100%;
  min-height: 220px;
}
</style>
