import { afterAll, afterEach, beforeAll, describe, expect, it } from 'vitest'
import { setupServer } from 'msw/node'
import { dashboardHandlers } from '@/mocks/handlers'
import { dashboardService } from '@/services/dashboardService'

const server = setupServer(...dashboardHandlers)

describe('dashboardService', () => {
  beforeAll(() => server.listen({ onUnhandledRequest: 'error' }))
  afterEach(() => server.resetHandlers())
  afterAll(() => server.close())

  it('returns dashboard data in mock mode', async () => {
    const data = await dashboardService.fetchDashboardData()

    expect(data.summary.metrics).toHaveLength(4)
    expect(data.trend.length).toBeGreaterThan(0)
    expect(data.categories.length).toBeGreaterThan(0)
    expect(data.ranking.length).toBeGreaterThan(0)
    expect(data.radar.series.length).toBeGreaterThan(0)
    expect(data.activities.length).toBeGreaterThan(0)
    expect(data.mapNodes.length).toBeGreaterThan(0)
  })

  it('returns summary metrics', async () => {
    const summary = await dashboardService.fetchDashboardSummary()

    expect(summary.metrics[0]?.label).toBe('今日访问量')
    expect(summary.updatedAt).toBeTruthy()
  })
})
