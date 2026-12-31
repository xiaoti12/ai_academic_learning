import { defineConfig } from 'vitepress'

export default defineConfig({
  lang: 'zh-CN',
  title: 'AI 科研实战手册',
  description: '给理论计算方向博士生的 AI 工具教程：ChatGPT / WorkBuddy / NotebookLM',
  base: '/',
  cleanUrls: true,
  themeConfig: {
    nav: [
      { text: '开始', link: '/guide/' },
      { text: 'ChatGPT', link: '/chatgpt/' },
      { text: 'WorkBuddy', link: '/workbuddy/' },
      { text: 'NotebookLM', link: '/notebooklm/' },
      { text: '综合实战', link: '/practice/' },
      { text: '提示词库', link: '/prompts/' }
    ],
    sidebar: [
      {
        text: '开始',
        items: [
          { text: '工具地图与学习路线', link: '/guide/' },
          { text: '安全边界与避坑', link: '/guide/safety' }
        ]
      },
      {
        text: '第一章 · ChatGPT',
        items: [
          { text: '把 ChatGPT 用顺手', link: '/chatgpt/' },
          { text: '科研场景实战', link: '/chatgpt/research' }
        ]
      },
      {
        text: '第二章 · WorkBuddy',
        items: [
          { text: '让 AI 直接动你的计算文件夹', link: '/workbuddy/' }
        ]
      },
      {
        text: '第三章 · NotebookLM',
        items: [
          { text: '把文献变成能对话的数据库', link: '/notebooklm/' }
        ]
      },
      {
        text: '第四章 · 综合实战',
        items: [
          { text: '三个科研小任务', link: '/practice/' },
          { text: '提示词模板库', link: '/prompts/' }
        ]
      }
    ],
    outline: { level: [2, 3], label: '本页目录' },
    docFooter: { prev: '上一页', next: '下一页' },
    search: {
      provider: 'local',
      options: {
        translations: {
          button: { buttonText: '搜索文档', buttonAriaLabel: '搜索文档' },
          modal: {
            noResultsText: '没有找到结果',
            resetButtonTitle: '清除查询',
            footer: { selectText: '选择', navigateText: '切换', closeText: '关闭' }
          }
        }
      }
    },
    footer: {
      message: '内部学习资料 · 内容基于 2026 年 12 月的界面与文档整理，产品更新后以你看到的为准',
      copyright: 'Made for 理论计算读博日常'
    }
  }
})
