export function formatNumber(value: number, fractionDigits = 0): string {
  if (!Number.isFinite(value)) {
    return '--'
  }

  return value.toLocaleString('zh-CN', {
    minimumFractionDigits: fractionDigits,
    maximumFractionDigits: fractionDigits,
  })
}

export function formatPercent(value: number, fractionDigits = 1): string {
  if (!Number.isFinite(value)) {
    return '--'
  }

  const prefix = value > 0 ? '+' : ''
  return `${prefix}${value.toFixed(fractionDigits)}%`
}

export function formatTime(date: Date): string {
  const pad = (num: number) => String(num).padStart(2, '0')
  return `${date.getFullYear()}-${pad(date.getMonth() + 1)}-${pad(date.getDate())} ${pad(date.getHours())}:${pad(date.getMinutes())}:${pad(date.getSeconds())}`
}

export function formatClock(date: Date): string {
  const pad = (num: number) => String(num).padStart(2, '0')
  return `${pad(date.getHours())}:${pad(date.getMinutes())}:${pad(date.getSeconds())}`
}
