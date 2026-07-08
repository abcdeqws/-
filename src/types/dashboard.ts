export interface MetricItem {
  key: string
  label: string
  value: number
  unit: string
  trend: number
  icon: string
}

export interface TrendPoint {
  time: string
  cpuUsage: number
  memUsed: number
}

export interface CategoryItem {
  name: string
  value: number
}

export interface RankingItem {
  name: string
  value: number
}

export interface RadarIndicator {
  name: string
  max: number
}

export interface RadarSeries {
  name: string
  value: number[]
}

export interface ActivityItem {
  id: string
  time: string
  level: 'info' | 'warning' | 'error' | 'success'
  message: string
}

export interface MapNode {
  name: string
  value: [number, number, number]
}

export interface DashboardSummary {
  metrics: MetricItem[]
  updatedAt: string
}

export interface DashboardData {
  summary: DashboardSummary
  trend: TrendPoint[]
  categories: CategoryItem[]
  ranking: RankingItem[]
  radar: {
    indicators: RadarIndicator[]
    series: RadarSeries[]
  }
  activities: ActivityItem[]
  mapNodes: MapNode[]
}

export type DataSourceMode = 'mock' | 'api'
