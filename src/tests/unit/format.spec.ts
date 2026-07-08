import { describe, expect, it } from 'vitest'
import { formatClock, formatNumber, formatPercent, formatTime } from '@/utils/format'

describe('format utils', () => {
  it('formats numbers with locale separators', () => {
    expect(formatNumber(128456)).toBe('128,456')
    expect(formatNumber(98.6, 1)).toBe('98.6')
  })

  it('formats percent with sign', () => {
    expect(formatPercent(12.6)).toBe('+12.6%')
    expect(formatPercent(-2.1)).toBe('-2.1%')
  })

  it('formats date and clock strings', () => {
    const date = new Date('2026-07-08T12:30:45')
    expect(formatTime(date)).toBe('2026-07-08 12:30:45')
    expect(formatClock(date)).toBe('12:30:45')
  })

  it('returns fallback for invalid numbers', () => {
    expect(formatNumber(Number.NaN)).toBe('--')
    expect(formatPercent(Number.POSITIVE_INFINITY)).toBe('--')
  })
})
