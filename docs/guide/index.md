# 工具地图与学习路线

你之前用 DeepSeek 网页版，那是典型的「聊天框」：你把文字贴进去，它给你一段答案。
这个教程里的三个工具，覆盖的是另外三层能力 —— **读你的资料、动手做事、自己去查**。

## 三个工具，各管一件事

<div class="flow">
  <div class="flow-node">
    <strong>ChatGPT（网页版）</strong>
    <span>随时能问的师兄：解释概念、润色英文、看你的图、帮你查 INCAR、写小脚本，还能自己上网做调研。</span>
  </div>
  <div class="flow-arrow">·</div>
  <div class="flow-node">
    <strong>NotebookLM</strong>
    <span>只读过你上传文献的图书管理员：回答必须基于原文，每句话都能点回出处，能生成对比表、思维导图、音频。</span>
  </div>
  <div class="flow-arrow">·</div>
  <div class="flow-node">
    <strong>WorkBuddy（桌面端）</strong>
    <span>能上手干活的助理：直接进你电脑里的文件夹，写脚本、跑批处理、把结果画成图。</span>
  </div>
</div>

## 什么时候用哪个

| 你想干的事 | 用哪个 | 为什么 |
| --- | --- | --- |
| 「这个公式 / 概念什么意思」 | ChatGPT | 要的是通用知识和讲解 |
| 「这三篇论文的方法有什么不同」 | NotebookLM | 它死磕你给的原文，还带引用 |
| 「20 个 VASP 目录的能量帮我汇总成表」 | WorkBuddy | 它真的能读写你磁盘上的文件 |
| 「帮我润色这段摘要」 | ChatGPT | 语言打磨，改完自己再读一遍 |
| 「这个方向近三年在做什么」 | ChatGPT 深度研究 | 它会自己检索几十个网页再写报告 |
| 「组会要讲这个方向，帮我理一下结构」 | NotebookLM | 思维导图 + 音频概览 |

::: tip 一句话原则
**ChatGPT 和 NotebookLM 会「自由发挥」，WorkBuddy 会真的动你的文件。**
前者必须核对出处，后者必须按安全方式用 —— 见 [安全边界与避坑](/guide/safety)。
:::

## 和你熟悉的 DeepSeek 差在哪

| 能力 | DeepSeek 网页版 | ChatGPT | NotebookLM | WorkBuddy |
| --- | --- | --- | --- | --- |
| 普通问答 | ✅ | ✅ | 只基于你的资料 | ✅ |
| 读你上传的 PDF | 逐次上传 | ✅ 每次上传 | ✅ 建资料库，一次几十篇 | ✅ 读整个文件夹 |
| 答案带原文出处 | ❌ | 部分（可搜网页） | ✅ 每句都能点回原文 | 需自己核对 |
| 在你的文件上跑代码 | ❌ | ✅ 沙箱里跑 | ❌ | ✅ 直接在你电脑上跑 |
| 自己去网上调研 | ❌ | ✅ 深度研究 | ✅ Fast Research | 部分 |
| 生成思维导图 / 音频 / 幻灯片 | ❌ | 部分 | ✅ 内置 | ✅ 能产出文件 |
| 操作本地文件夹 | ❌ | ❌（需上传） | ❌ | ✅ |
| 国内直接可用 | ✅ | 需网络条件 | 需网络条件 | ✅ |

## 学习路线：三个晚上，每天半小时

<div class="flow">
  <div class="flow-node">
    <strong>第 1 晚 · ChatGPT</strong>
    <span>读完第一章，做两个小任务，学会「把问题写清楚」。</span>
  </div>
  <div class="flow-arrow">→</div>
  <div class="flow-node">
    <strong>第 2 晚 · NotebookLM</strong>
    <span>建一个自己课题的笔记本，传 3~5 篇 PDF，做一次跨文献提问。</span>
  </div>
  <div class="flow-arrow">→</div>
  <div class="flow-node">
    <strong>第 3 晚 · WorkBuddy</strong>
    <span>复制一份计算目录到练习文件夹，让它汇总能量和收敛情况。</span>
  </div>
  <div class="flow-arrow">→</div>
  <div class="flow-node">
    <strong>周末 · 综合实战</strong>
    <span>三个小任务串起来，形成自己的工作流。</span>
  </div>
</div>

## 这本教程怎么读

- **动手任务**：看到这种卡片就点开跟着做。做一次比看十遍有用。
- **提示词盒**：深色框里的内容可以直接复制，方括号 `[...]` 换成你自己的内容。
- **截图**：NotebookLM 和 ChatGPT 的图是真实界面截图；标了「待补截图」的，是留给你在自己机器上对照的位置。

## 现在就能做的第一件事

在备忘录里写下你最近最烦的三件科研小事，比如：

1. 「这周又下了 8 篇论文，不知道哪篇有用」
2. 「20 个算例的能量我都是一个个打开 OUTCAR 抄的」
3. 「审稿意见回来两条，不知道怎么回」

写完再往后看。每学完一个工具，回头看看能不能解决其中一件 —— 能解决一件，这章就没白学。
