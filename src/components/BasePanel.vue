<script setup lang="ts">
defineProps<{
  title: string
  subtitle?: string
}>()
</script>

<template>
  <section class="base-panel">
    <header v-if="title" class="base-panel__header">
      <div class="base-panel__decor left"></div>
      <h3 class="base-panel__title">{{ title }}</h3>
      <div class="base-panel__decor right"></div>
    </header>
    <div class="base-panel__body">
      <slot />
    </div>
  </section>
</template>

<style scoped>
.base-panel {
  height: 100%;
  display: flex;
  flex-direction: column;
  background: linear-gradient(180deg, rgb(8 28 56 / 72%) 0%, rgb(4 18 38 / 88%) 100%);
  border: 1px solid rgb(0 198 255 / 28%);
  box-shadow:
    inset 0 0 24px rgb(0 180 255 / 8%),
    0 0 18px rgb(0 120 255 / 10%);
  border-radius: 8px;
  overflow: hidden;
}

.base-panel__header {
  display: flex;
  align-items: center;
  justify-content: center;
  gap: 12px;
  padding: 10px 16px 8px;
  border-bottom: 1px solid rgb(0 198 255 / 18%);
  background: linear-gradient(90deg, transparent, rgb(0 180 255 / 10%), transparent);
}

.base-panel__title {
  margin: 0;
  font-size: 16px;
  font-weight: 600;
  letter-spacing: 1px;
  color: #8fe8ff;
  text-shadow: 0 0 8px rgb(0 198 255 / 45%);
}

.base-panel__decor {
  width: 48px;
  height: 2px;
  background: linear-gradient(90deg, transparent, #00c6ff, transparent);
}

.base-panel__decor.left {
  transform: scaleX(-1);
}

.base-panel__body {
  flex: 1;
  min-height: 0;
  padding: 12px;
}
</style>
