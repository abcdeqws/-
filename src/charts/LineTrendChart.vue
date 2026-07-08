<script setup lang="ts">
import * as echarts from 'echarts'
import { onBeforeUnmount, onMounted, ref, watch } from 'vue'
import type { TrendPoint } from '@/types/dashboard'

const props = defineProps<{
  data: TrendPoint[]
}>()

const chartRef = ref<HTMLDivElement>()
let chart: echarts.ECharts | null = null

function renderChart() {
  if (!chart) return

  chart.setOption({
    grid: { left: 40, right: 20, top: 30, bottom: 30 },
    tooltip: { trigger: 'axis' },
    legend: {
      data: ['CPU使用率', '内存占用(MB)'],
      textStyle: { color: '#8fb6d9' },
      top: 0,
    },
    xAxis: {
      type: 'category',
      data: props.data.map((item) => item.time),
      axisLine: { lineStyle: { color: '#2a5f88' } },
      axisLabel: { color: '#8fb6d9' },
    },
    yAxis: {
      type: 'value',
      axisLine: { show: false },
      splitLine: { lineStyle: { color: 'rgba(0, 198, 255, 0.08)' } },
      axisLabel: { color: '#8fb6d9' },
    },
    series: [
      {
        name: 'CPU使用率',
        type: 'line',
        smooth: true,
        symbol: 'circle',
        symbolSize: 6,
        lineStyle: { width: 3, color: '#00c6ff' },
        itemStyle: { color: '#00c6ff' },
        areaStyle: {
          color: new echarts.graphic.LinearGradient(0, 0, 0, 1, [
            { offset: 0, color: 'rgba(0, 198, 255, 0.35)' },
            { offset: 1, color: 'rgba(0, 198, 255, 0.02)' },
          ]),
        },
        data: props.data.map((item) => item.cpuUsage),
      },
      {
        name: '内存占用(MB)',
        type: 'line',
        smooth: true,
        symbol: 'circle',
        symbolSize: 6,
        lineStyle: { width: 2, color: '#00ffd0' },
        itemStyle: { color: '#00ffd0' },
        data: props.data.map((item) => item.memUsed),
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
  <div ref="chartRef" class="chart-container" data-testid="line-trend-chart"></div>
</template>

<style scoped>
.chart-container {
  width: 100%;
  height: 100%;
  min-height: 220px;
}
</style>
