<script setup lang="ts">
import * as echarts from 'echarts'
import { onBeforeUnmount, onMounted, ref, watch } from 'vue'
import type { MapNode } from '@/types/dashboard'

const props = defineProps<{
  data: MapNode[]
}>()

const chartRef = ref<HTMLDivElement>()
let chart: echarts.ECharts | null = null

function renderChart() {
  if (!chart) return

  const maxValue = Math.max(...props.data.map((item) => item.value[2]))

  chart.setOption({
    grid: { left: 20, right: 20, top: 30, bottom: 20 },
    tooltip: {
      trigger: 'item',
      formatter: (params: { name: string; value: [number, number, number] }) =>
        `${params.name}<br/>活跃指数: ${params.value[2]}`,
    },
    xAxis: {
      type: 'value',
      min: 100,
      max: 125,
      show: false,
    },
    yAxis: {
      type: 'value',
      min: 18,
      max: 42,
      show: false,
    },
    series: [
      {
        type: 'scatter',
        symbolSize: (val: number[]) => 12 + (val[2] / maxValue) * 28,
        itemStyle: {
          color: new echarts.graphic.RadialGradient(0.4, 0.3, 1, [
            { offset: 0, color: '#00ffd0' },
            { offset: 1, color: '#0078ff' },
          ]),
          shadowBlur: 16,
          shadowColor: 'rgba(0, 198, 255, 0.6)',
        },
        label: {
          show: true,
          position: 'top',
          color: '#c8efff',
          fontSize: 11,
        },
        data: props.data.map((item) => ({
          name: item.name,
          value: item.value,
        })),
      },
      {
        type: 'effectScatter',
        symbolSize: (val: number[]) => 8 + (val[2] / maxValue) * 16,
        rippleEffect: { brushType: 'stroke', scale: 3 },
        itemStyle: {
          color: '#00c6ff',
          shadowBlur: 10,
          shadowColor: '#00c6ff',
        },
        data: props.data.slice(0, 3).map((item) => ({
          name: item.name,
          value: item.value,
        })),
      },
    ],
    graphic: [
      {
        type: 'rect',
        left: 'center',
        top: 'middle',
        shape: { width: 760, height: 420, r: 12 },
        style: {
          fill: 'rgba(0, 40, 80, 0.25)',
          stroke: 'rgba(0, 198, 255, 0.25)',
          lineWidth: 1,
        },
      },
      {
        type: 'text',
        left: 'center',
        top: 24,
        style: {
          text: '全国核心城市态势总览',
          fill: '#8fe8ff',
          font: '14px sans-serif',
        },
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
  <div ref="chartRef" class="chart-container" data-testid="map-overview-chart"></div>
</template>

<style scoped>
.chart-container {
  width: 100%;
  height: 100%;
  min-height: 420px;
}
</style>
