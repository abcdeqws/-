import { setupWorker } from 'msw/browser'
import { dashboardHandlers } from './handlers'

export const worker = setupWorker(...dashboardHandlers)
