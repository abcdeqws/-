import { expect, test } from '@playwright/test'

test('dashboard page renders correctly', async ({ page }) => {
  await page.goto('/')

  await expect(page).toHaveTitle(/如意数据大屏 RuyiBigScreen/)

  const title = page.getByTestId('screen-title')
  await expect(title).toBeVisible()
  await expect(title).toContainText('如意数据大屏 RuyiBigScreen')

  const metricCard = page.getByTestId('metric-visits')
  await expect(metricCard).toBeVisible({ timeout: 15000 })
  await expect(metricCard).toContainText('今日访问量')

  const chart = page.getByTestId('line-trend-chart')
  await expect(chart).toBeVisible()

  const mapChart = page.getByTestId('map-overview-chart')
  await expect(mapChart).toBeVisible()

  const activityList = page.getByTestId('activity-list')
  await expect(activityList).toBeVisible()

  const bodyText = await page.locator('body').innerText()
  expect(bodyText.length).toBeGreaterThan(100)

  const consoleErrors: string[] = []
  page.on('console', (msg) => {
    if (msg.type() === 'error') {
      consoleErrors.push(msg.text())
    }
  })

  await page.waitForTimeout(1000)

  const criticalErrors = consoleErrors.filter(
    (msg) => !msg.includes('favicon') && !msg.includes('DevTools'),
  )
  expect(criticalErrors).toEqual([])
})
