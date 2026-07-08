import axios from 'axios'
import { logger } from '@/logs/logger'
import { getApiBaseUrl } from './dataSource'

export const http = axios.create({
  baseURL: getApiBaseUrl(),
  timeout: 15000,
  headers: {
    'Content-Type': 'application/json',
  },
})

http.interceptors.request.use(
  (config) => {
    logger.debug('HTTP request', {
      method: config.method,
      url: config.url,
    })
    return config
  },
  (error) => {
    logger.error('HTTP request error', { error })
    return Promise.reject(error)
  },
)

http.interceptors.response.use(
  (response) => {
    logger.debug('HTTP response', {
      url: response.config.url,
      status: response.status,
    })
    return response
  },
  (error) => {
    logger.error('HTTP response error', {
      url: error.config?.url,
      message: error.message,
    })
    return Promise.reject(error)
  },
)
