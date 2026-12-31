<script setup lang="ts">
defineProps<{
  src?: string
  caption?: string
  alt?: string
  note?: string
  width?: string
}>()
</script>

<template>
  <figure class="shot" :class="{ 'is-placeholder': !src }">
    <img
      v-if="src"
      :src="src"
      :alt="alt || caption || ''"
      :style="width ? { maxWidth: width } : undefined"
      decoding="async"
    />
    <div v-else class="shot-empty">
      <span class="shot-icon" aria-hidden="true">▣</span>
      <span class="shot-title">{{ caption }}</span>
      <span v-if="note" class="shot-note">待补截图：{{ note }}</span>
    </div>
    <figcaption v-if="caption && src">{{ caption }}</figcaption>
  </figure>
</template>
