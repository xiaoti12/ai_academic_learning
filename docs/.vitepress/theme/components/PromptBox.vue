<script setup lang="ts">
import { ref } from 'vue'

defineProps<{ title?: string }>()

const root = ref<HTMLElement | null>(null)
const copied = ref(false)

function readText(): string {
  const el = root.value?.querySelector('pre code') ?? root.value?.querySelector('pre')
  return (el?.textContent ?? '').replace(/^\n+|\n+$/g, '')
}

async function copy() {
  const text = readText()
  if (!text) return
  try {
    await navigator.clipboard.writeText(text)
  } catch {
    const ta = document.createElement('textarea')
    ta.value = text
    ta.style.position = 'fixed'
    ta.style.opacity = '0'
    document.body.appendChild(ta)
    ta.select()
    document.execCommand('copy')
    document.body.removeChild(ta)
  }
  copied.value = true
  setTimeout(() => (copied.value = false), 1600)
}
</script>

<template>
  <div ref="root" class="prompt">
    <div class="prompt-bar">
      <span class="prompt-title">{{ title || '提示词' }}</span>
      <button type="button" class="prompt-copy" @click="copy">
        {{ copied ? '已复制' : '复制' }}
      </button>
    </div>
    <div class="prompt-body">
      <slot />
    </div>
  </div>
</template>
