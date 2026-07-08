<script setup lang="ts">
import { onBeforeUnmount, onMounted, ref } from 'vue'
import { calcScale, createResizeObserver, DESIGN_HEIGHT, DESIGN_WIDTH } from '@/utils/resize'

const scale = ref(1)

function updateScale() {
  scale.value = calcScale(window.innerWidth, window.innerHeight)
}

let dispose: (() => void) | undefined

onMounted(() => {
  updateScale()
  dispose = createResizeObserver(updateScale)
})

onBeforeUnmount(() => {
  dispose?.()
})
</script>

<template>
  <div class="big-screen-wrapper">
    <div
      class="big-screen-container"
      :style="{
        width: `${DESIGN_WIDTH}px`,
        height: `${DESIGN_HEIGHT}px`,
        transform: `scale(${scale})`,
      }"
    >
      <slot />
    </div>
  </div>
</template>

<style scoped>
.big-screen-wrapper {
  width: 100vw;
  height: 100vh;
  overflow: hidden;
  display: flex;
  align-items: center;
  justify-content: center;
  background:
    radial-gradient(circle at 20% 20%, rgb(0 180 255 / 12%), transparent 35%),
    radial-gradient(circle at 80% 10%, rgb(0 255 200 / 10%), transparent 30%),
    radial-gradient(circle at 50% 100%, rgb(0 120 255 / 8%), transparent 40%),
    linear-gradient(180deg, #020b1a 0%, #041428 45%, #020817 100%);
}

.big-screen-container {
  transform-origin: center center;
  position: relative;
  color: #d7ecff;
  font-family: 'Segoe UI', 'PingFang SC', 'Microsoft YaHei', sans-serif;
}
</style>
