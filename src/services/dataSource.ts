import type { DataSourceMode } from '@/types/dashboard'

export function getDataSourceMode(): DataSourceMode {
  const mode = import.meta.env.VITE_DATA_SOURCE
  return mode === 'api' ? 'api' : 'mock'
}

export function isMockMode(): boolean {
  return getDataSourceMode() === 'mock'
}

export function getApiBaseUrl(): string {
  return import.meta.env.VITE_API_BASE_URL || '/api'
}
