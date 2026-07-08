import { createApp } from 'vue'
import { createPinia } from 'pinia'
import { logger } from '@/logs/logger'
import { isMockMode } from '@/services/dataSource'
import '@/style.css'
import App from './App.vue'

async function enableMocking() {
  if (!isMockMode()) {
    logger.info('Data source mode: api')
    return
  }

  const { worker } = await import('@/mocks/browser')
  await worker.start({ onUnhandledRequest: 'bypass' })
  logger.info('MSW mock service started')
}

async function bootstrap() {
  try {
    await enableMocking()
    const app = createApp(App)
    app.use(createPinia())
    app.mount('#app')
    logger.info('RuyiBigScreen application mounted')
  } catch (error) {
    logger.error('Application bootstrap failed', { error })
  }
}

bootstrap()
