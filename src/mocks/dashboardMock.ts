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
    key: 'hosts',
    label: '监控主机数',
    value: 20,
    unit: '台',
    trend: 0,
    icon: 'hosts',
  },
  {
    key: 'cpu',
    label: '平均CPU使用率',
    value: 52.3,
    unit: '%',
    trend: 3.2,
    icon: 'cpu',
  },
  {
    key: 'disk',
    label: '平均磁盘利用率',
    value: 58.7,
    unit: '%',
    trend: 8.7,
    icon: 'disk',
  },
  {
    key: 'alerts',
    label: '告警主机数',
    value: 6,
    unit: '台',
    trend: -6,
    icon: 'health',
  },
]

export const mockTrend: TrendPoint[] = [
  { time: '07-01 00:00', cpuUsage: 45.2, memUsed: 82000 },
  { time: '07-01 04:00', cpuUsage: 48.6, memUsed: 85000 },
  { time: '07-01 08:00', cpuUsage: 52.1, memUsed: 91000 },
  { time: '07-01 12:00', cpuUsage: 58.4, memUsed: 98000 },
  { time: '07-01 16:00', cpuUsage: 61.2, memUsed: 102000 },
  { time: '07-01 20:00', cpuUsage: 55.8, memUsed: 96000 },
  { time: '07-02 00:00', cpuUsage: 49.3, memUsed: 88000 },
  { time: '07-02 04:00', cpuUsage: 46.7, memUsed: 86000 },
]

export const mockCategories: CategoryItem[] = [
  { name: 'A机房', value: 7 },
  { name: 'B机房', value: 5 },
  { name: 'E机房', value: 4 },
  { name: 'C机房', value: 3 },
  { name: 'D机房', value: 1 },
]

export const mockRanking: RankingItem[] = [
  { name: 'server-010.hismartlab.cn', value: 89.5 },
  { name: 'server-017.hismartlab.cn', value: 82.3 },
  { name: 'server-001.hismartlab.cn', value: 75.4 },
  { name: 'server-016.hismartlab.cn', value: 71.2 },
  { name: 'server-012.hismartlab.cn', value: 68.9 },
  { name: 'server-008.hismartlab.cn', value: 65.1 },
  { name: 'server-003.hismartlab.cn', value: 62.4 },
  { name: 'server-015.hismartlab.cn', value: 58.7 },
]

export const mockRadarIndicators = [
  { name: 'CPU', max: 100 },
  { name: '内存', max: 100 },
  { name: '负载', max: 100 },
  { name: '网络', max: 100 },
  { name: '磁盘', max: 100 },
  { name: '进程', max: 100 },
]

export const mockRadarSeries: RadarSeries[] = [
  {
    name: '当前集群',
    value: [72, 68, 55, 62, 58, 70],
  },
  {
    name: '基准线',
    value: [60, 56, 43, 50, 46, 58],
  },
]

export const mockActivities: ActivityItem[] = [
  {
    id: '1',
    time: '14:32:18',
    level: 'error',
    message: 'server-010.hismartlab.cn sda_util 磁盘利用率 99.51%',
  },
  {
    id: '2',
    time: '14:28:06',
    level: 'warning',
    message: 'server-017.hismartlab.cn CPU 使用率达 82.3%',
  },
  {
    id: '3',
    time: '14:25:40',
    level: 'warning',
    message: 'server-001.hismartlab.cn CPU 使用率达 75.4%',
  },
  {
    id: '4',
    time: '14:22:18',
    level: 'error',
    message: 'server-012.hismartlab.cn sdd_util 磁盘利用率 89.96%',
  },
  {
    id: '5',
    time: '14:18:06',
    level: 'info',
    message: 'pref_tsar 性能数据同步完成（1小时/次）',
  },
  {
    id: '6',
    time: '14:15:33',
    level: 'success',
    message: 'disk_tsar 磁盘监控采集正常（5分钟/次）',
  },
  {
    id: '7',
    time: '14:12:01',
    level: 'warning',
    message: 'server-016.hismartlab.cn sda_util 磁盘利用率 88.47%',
  },
  {
    id: '8',
    time: '14:08:27',
    level: 'info',
    message: '20 台主机 ER 关联校验通过',
  },
]

export const mockMapNodes: MapNode[] = [
  { name: 'A机房', value: [1, 4, 54.2] },
  { name: 'B机房', value: [2, 3, 48.6] },
  { name: 'C机房', value: [3, 2, 51.3] },
  { name: 'D机房', value: [4, 1, 46.8] },
  { name: 'E机房', value: [2.5, 1.5, 49.5] },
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
