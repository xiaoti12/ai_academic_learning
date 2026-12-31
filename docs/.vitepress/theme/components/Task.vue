<script setup lang="ts">
import { ref } from 'vue'

defineProps<{
  title: string
  goal?: string
  time?: string
  level?: string
  check?: string[]
}>()

const open = ref(false)

function toggle() {
  open.value = !open.value
}
</script>

<template>
  <section class="task" :class="{ 'is-open': open }">
    <div
      class="task-head"
      role="button"
      tabindex="0"
      :aria-expanded="open"
      @click="toggle"
      @keydown.enter.prevent="toggle"
      @keydown.space.prevent="toggle"
    >
      <span class="task-badge">动手任务</span>
      <span class="task-title">{{ title }}</span>
      <span class="task-meta">
        <span v-if="level" class="task-pill">{{ level }}</span>
        <span v-if="time" class="task-pill">{{ time }}</span>
        <span class="task-toggle">{{ open ? '收起' : '展开' }}</span>
      </span>
    </div>

    <div v-show="open" class="task-body">
      <p v-if="goal" class="task-goal">{{ goal }}</p>
      <slot />
      <div v-if="check && check.length" class="task-check">
        <p class="task-check-title">做完对照一下</p>
        <ul>
          <li v-for="item in check" :key="item">{{ item }}</li>
        </ul>
      </div>
    </div>
  </section>
</template>
