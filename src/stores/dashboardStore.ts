import { defineStore } from 'pinia'
import { ref } from 'vue'
import { logger } from '@/logs/logger'
import { dashboardService } from '@/services/dashboardService'
import type { DashboardData } from '@/types/dashboard'

export const useDashboardStore = defineStore('dashboard', () => {
  const data = ref<DashboardData | null>(null)
  const loading = ref(false)
  const error = ref<string | null>(null)
  const lastUpdated = ref<string>('')

  async function loadDashboard() {
    loading.value = true
    error.value = null

    try {
      const result = await dashboardService.fetchDashboardData()
      data.value = result
      lastUpdated.value = result.summary.updatedAt
      logger.info('Dashboard data loaded')
    } catch (err) {
      error.value = err instanceof Error ? err.message : '数据加载失败'
      logger.error('Failed to load dashboard data', { error: error.value })
    } finally {
      loading.value = false
    }
  }

  return {
    data,
    loading,
    error,
    lastUpdated,
    loadDashboard,
  }
})
