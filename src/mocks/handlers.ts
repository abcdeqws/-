import { http, HttpResponse, delay } from 'msw'
import { buildMockDashboardData, buildMockSummary } from './dashboardMock'

const mockDelay = 200

export const dashboardHandlers = [
  http.get('/api/dashboard/summary', async () => {
    await delay(mockDelay)
    return HttpResponse.json(buildMockSummary())
  }),

  http.get('/api/dashboard/all', async () => {
    await delay(mockDelay)
    return HttpResponse.json(buildMockDashboardData())
  }),

  http.get('/api/dashboard/trend', async () => {
    await delay(mockDelay)
    return HttpResponse.json(buildMockDashboardData().trend)
  }),

  http.get('/api/dashboard/categories', async () => {
    await delay(mockDelay)
    return HttpResponse.json(buildMockDashboardData().categories)
  }),

  http.get('/api/dashboard/ranking', async () => {
    await delay(mockDelay)
    return HttpResponse.json(buildMockDashboardData().ranking)
  }),

  http.get('/api/dashboard/radar', async () => {
    await delay(mockDelay)
    const { radar } = buildMockDashboardData()
    return HttpResponse.json(radar)
  }),

  http.get('/api/dashboard/activities', async () => {
    await delay(mockDelay)
    return HttpResponse.json(buildMockDashboardData().activities)
  }),

  http.get('/api/dashboard/map', async () => {
    await delay(mockDelay)
    return HttpResponse.json(buildMockDashboardData().mapNodes)
  }),
]
