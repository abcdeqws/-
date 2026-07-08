import type {
  ActivityItem,
  CategoryItem,
  DashboardData,
  DashboardSummary,
  MapNode,
  MetricItem,
  RadarSeries,
  RankingItem,
  TrendPoint,
} from '@/types/dashboard'

export const mockMetrics: MetricItem[] = [
  {
    key: 'visits',
    label: '今日访问量',
    value: 128456,
    unit: '次',
    trend: 12.6,
    icon: 'visits',
  },
  {
    key: 'orders',
    label: '实时订单数',
    value: 3842,
    unit: '单',
    trend: 8.3,
    icon: 'orders',
  },
  {
    key: 'users',
    label: '活跃用户数',
    value: 9567,
    unit: '人',
    trend: -2.1,
    icon: 'users',
  },
  {
    key: 'health',
    label: '系统健康度',
    value: 98.6,
    unit: '%',
    trend: 0.4,
    icon: 'health',
  },
]

export const mockTrend: TrendPoint[] = [
  { time: '00:00', visits: 3200, orders: 120 },
  { time: '04:00', visits: 2800, orders: 98 },
  { time: '08:00', visits: 5600, orders: 210 },
  { time: '10:00', visits: 8200, orders: 320 },
  { time: '12:00', visits: 9600, orders: 380 },
  { time: '14:00', visits: 10400, orders: 410 },
  { time: '16:00', visits: 11200, orders: 445 },
  { time: '18:00', visits: 9800, orders: 390 },
  { time: '20:00', visits: 7600, orders: 300 },
  { time: '22:00', visits: 5400, orders: 210 },
]

export const mockCategories: CategoryItem[] = [
  { name: '电商零售', value: 3350 },
  { name: '金融服务', value: 2480 },
  { name: '教育培训', value: 1820 },
  { name: '医疗健康', value: 1560 },
  { name: '智能制造', value: 1290 },
  { name: '其他', value: 980 },
]

export const mockRanking: RankingItem[] = [
  { city: '上海', value: 9820 },
  { city: '北京', value: 9340 },
  { city: '深圳', value: 8760 },
  { city: '广州', value: 8120 },
  { city: '杭州', value: 7680 },
  { city: '成都', value: 6540 },
  { city: '武汉', value: 5980 },
  { city: '南京', value: 5420 },
]

export const mockRadarIndicators = [
  { name: '响应速度', max: 100 },
  { name: '稳定性', max: 100 },
  { name: '安全性', max: 100 },
  { name: '可用性', max: 100 },
  { name: '扩展性', max: 100 },
  { name: '用户体验', max: 100 },
]

export const mockRadarSeries: RadarSeries[] = [
  {
    name: '当前系统',
    value: [92, 88, 95, 90, 86, 91],
  },
  {
    name: '行业均值',
    value: [78, 82, 80, 76, 74, 79],
  },
]

export const mockActivities: ActivityItem[] = [
  {
    id: '1',
    time: '23:58:12',
    level: 'success',
    message: '华东节点流量峰值已平稳回落',
  },
  {
    id: '2',
    time: '23:55:40',
    level: 'info',
    message: '实时订单同步任务执行完成',
  },
  {
    id: '3',
    time: '23:52:18',
    level: 'warning',
    message: '华南区域 API 响应延迟轻微上升',
  },
  {
    id: '4',
    time: '23:48:06',
    level: 'info',
    message: '用户画像缓存刷新成功',
  },
  {
    id: '5',
    time: '23:45:33',
    level: 'success',
    message: '数据大屏 Mock 服务运行正常',
  },
  {
    id: '6',
    time: '23:42:01',
    level: 'error',
    message: '西北备用节点心跳超时，已自动切换',
  },
  {
    id: '7',
    time: '23:38:27',
    level: 'info',
    message: '访问趋势预测模型更新完成',
  },
  {
    id: '8',
    time: '23:35:09',
    level: 'warning',
    message: '数据库连接池使用率超过 75%',
  },
]

export const mockMapNodes: MapNode[] = [
  { name: '北京', value: [116.4, 39.9, 9340] },
  { name: '上海', value: [121.5, 31.2, 9820] },
  { name: '广州', value: [113.3, 23.1, 8120] },
  { name: '深圳', value: [114.1, 22.5, 8760] },
  { name: '成都', value: [104.1, 30.6, 6540] },
  { name: '武汉', value: [114.3, 30.6, 5980] },
  { name: '杭州', value: [120.2, 30.3, 7680] },
  { name: '西安', value: [108.9, 34.3, 4320] },
]

export function buildMockSummary(): DashboardSummary {
  return {
    metrics: mockMetrics,
    updatedAt: new Date().toISOString(),
  }
}

export function buildMockDashboardData(): DashboardData {
  return {
    summary: buildMockSummary(),
    trend: mockTrend,
    categories: mockCategories,
    ranking: mockRanking,
    radar: {
      indicators: mockRadarIndicators,
      series: mockRadarSeries,
    },
    activities: mockActivities,
    mapNodes: mockMapNodes,
  }
}
