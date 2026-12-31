# AI 科研实战手册

给做理论计算（VASP / Gaussian）的博士生看的 AI 工具教程：ChatGPT、WorkBuddy、NotebookLM。
基于 VitePress 构建，产物是纯静态站点。

## 本地运行

```bash
npm install
npm run dev      # 开发：http://localhost:5173，改完保存即刷新
npm run build    # 构建到 docs/.vitepress/dist
npm run preview  # 预览构建结果：http://localhost:4173
```

## 部署

**Vercel**：直接导入仓库即可，仓库里已经带了 `vercel.json`（构建命令 `npm run build`，产物目录 `docs/.vitepress/dist`）。

**自己的服务器**：把 `docs/.vitepress/dist` 整个目录丢到 nginx 的静态目录里就行，不需要任何后端。

如果部署在子路径（比如 `https://xxx.com/tutorial/`），把 `docs/.vitepress/config.mts` 里的 `base: '/'` 改成 `base: '/tutorial/'` 再重新构建。

## 目录结构

```
docs/
  index.md              首页
  guide/                工具地图、学习路线、安全边界
  chatgpt/              第一章：特色功能 + 科研场景实战
  workbuddy/            第二章：本地 Agent
  notebooklm/           第三章：文献库
  practice/             第四章：三个综合任务
  prompts/              提示词模板库
  public/images/        截图（chatgpt/ 与 notebooklm/）
  .vitepress/
    config.mts          导航、侧边栏、搜索、页脚
    theme/              自定义组件与样式
      components/Task.vue       动手任务卡片（可折叠）
      components/PromptBox.vue  提示词盒（带复制按钮）
      components/Shot.vue       截图 / 待补截图占位
      custom.css                全部自定义样式
```

## 常用写法

**任务卡片**

```md
<Task
  title="任务标题"
  goal="一句话说明目标"
  time="10 分钟"
  level="入门"
  :check="['验收标准 1', '验收标准 2']"
>

步骤写在这里，用普通 Markdown。

</Task>
```

**提示词盒**（内容写在代码块里，换行和缩进会原样保留，复制按钮复制的就是这段文本）

````md
<PromptBox title="标题">

```text
提示词正文
```

</PromptBox>
````

**截图**

```md
<Shot src="/images/notebooklm/01-three-panes.jpg" caption="图注" />
<Shot src="/images/chatgpt/03-more-menu.jpg" width="340px" caption="小图可以限制宽度" />
<Shot caption="还没有截图时显示的占位" note="这里写要截什么，方便以后补" />
```

## 补 WorkBuddy 截图

第二章里有两处「待补截图」占位。装好 WorkBuddy 桌面端后：

1. 按占位上的说明截一张图，存成 JPG 放到 `docs/public/images/workbuddy/`；
2. 把对应的 `<Shot caption="..." note="..." />` 改成 `<Shot src="/images/workbuddy/xxx.jpg" caption="..." />`；
3. `npm run dev` 看一眼位置对不对。

## 内容更新

- NotebookLM 与 ChatGPT 的界面会变，截图过期了重新截一张同名替换即可。
- 提示词模板集中在 `docs/prompts/`，正文里引用时尽量从那里复制，避免两处不一致。
