export interface ScreenSize {
  width: number
  height: number
}

export const DESIGN_WIDTH = 1920
export const DESIGN_HEIGHT = 1080

export function calcScale(
  windowWidth: number,
  windowHeight: number,
  designWidth = DESIGN_WIDTH,
  designHeight = DESIGN_HEIGHT,
): number {
  const scaleX = windowWidth / designWidth
  const scaleY = windowHeight / designHeight
  return Math.min(scaleX, scaleY)
}

export function getScreenSize(): ScreenSize {
  return {
    width: window.innerWidth,
    height: window.innerHeight,
  }
}

export function createResizeObserver(callback: () => void): () => void {
  const handler = () => callback()
  window.addEventListener('resize', handler)
  return () => window.removeEventListener('resize', handler)
}
