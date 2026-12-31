import DefaultTheme from 'vitepress/theme'
import type { Theme } from 'vitepress'
import Task from './components/Task.vue'
import Shot from './components/Shot.vue'
import PromptBox from './components/PromptBox.vue'
import './custom.css'

export default {
  extends: DefaultTheme,
  enhanceApp({ app }) {
    app.component('Task', Task)
    app.component('Shot', Shot)
    app.component('PromptBox', PromptBox)
  }
} satisfies Theme
