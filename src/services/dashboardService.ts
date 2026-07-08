import { logger } from '@/logs/logger'
import type { DashboardData, DashboardSummary } from '@/types/dashboard'
import { getDataSourceMode } from './dataSource'
import { http } from './http'

const DASHBOARD_ENDPOINTS = {
  all: '/dashboard/all',
  summary: '/dashboard/summary',
  trend: '/dashboard/trend',
  categories: '/dashboard/categories',
  ranking: '/dashboard/ranking',
  radar: '/dashboard/radar',
  activities: '/dashboard/activities',
  map: '/dashboard/map',
} as const

export async function fetchDashboardData(): Promise<DashboardData> {
  const mode = getDataSourceMode()
  logger.info('Fetching dashboard data', { mode })

  if (mode === 'api') {
    const { data } = await http.get<DashboardData>(DASHBOARD_ENDPOINTS.all)
    return data
  }

  const { data } = await http.get<DashboardData>(DASHBOARD_ENDPOINTS.all)
  return data
}

export async function fetchDashboardSummary(): Promise<DashboardSummary> {
  const mode = getDataSourceMode()
  logger.info('Fetching dashboard summary', { mode })

  const { data } = await http.get<DashboardSummary>(DASHBOARD_ENDPOINTS.summary)
  return data
}

export const dashboardService = {
  fetchDashboardData,
  fetchDashboardSummary,
}
