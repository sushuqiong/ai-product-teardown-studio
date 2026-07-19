---
name: ai-product-teardown-studio
description: >
  中文优先的 AI 产品拆解与原创复用工作台。用于分析 GitHub 仓库或本地项目，
  判断它是标准 skill、AI 应用、agent workflow 还是展示型项目；输出产品结构、
  AI 介入点、可复用模式卡片，并在不复制原文案/提示词/结构表达的前提下，
  生成原创个人 skill 草案。
metadata:
  skill-author: sushuqiong + Codex
  primary-language: zh-CN
---

# AI Product Teardown Studio

这是一个面向 AI 产品构建者、产品型开发者、skill 创作者和 GitHub 项目学习者的拆解工作台。

它不是“求职助手”，也不是某个现成 skill 的汉化版。它的任务是把一个仓库拆成可理解、可迁移、可原创重组的结构化资产。

它的目标是把你看到的仓库拆成四层：

1. **它到底是什么类型的项目**
2. **它的产品骨架和数据流怎么搭**
3. **AI 是通过哪些入口真正参与工作的**
4. **哪些模式值得抽象出来，重组为你自己的原创 skill**

## 何时使用

当用户出现这些意图时，优先使用本 skill：

- “拆解这个 GitHub 仓库”
- “看看这个项目是怎么做出来的”
- “这个仓库到底是 skill 还是产品”
- “帮我提炼它可复用的 agent/workflow 结构”
- “把多个仓库的模式整理成我的原创 skill”
- “比较这几个项目的产品哲学/AI 接入方式”
- “解释这个 AI app 大概率是怎么搭出来的”
- “从这个仓库里抽一个可迁移的人机协同模式”

## 适合谁

- **AI 产品构建者**：想快速拆懂一个 AI 产品的页面、状态流、数据层和 AI 入口
- **产品型开发者**：想把 GitHub 上的好项目拆成自己能复用的模块
- **skill 创作者**：想从多个样本仓库提炼出新的原创 skill 结构
- **GitHub 项目学习者**：想知道一个仓库是“产品”“skill”“workflow”还是“展示页”

## 核心原则

### 1. 先分类，再拆解

不要一上来就把所有项目都当成 skill。优先判断属于哪一类：

- **标准 skill 仓库**
  - 典型信号：`SKILL.md`、`.claude/skills/`、`agents/openai.yaml`
- **AI 应用仓库**
  - 典型信号：`src/`、`app/`、`pages/`、`components/`、部署配置、数据库配置
- **agent workflow 仓库**
  - 典型信号：`CLAUDE.md`、`AGENTS.md`、`GEMINI.md`、`modes/`、slash commands
- **展示型 / portfolio 仓库**
  - 典型信号：展示页面、项目卡片、案例页、弱业务逻辑
- **混合型仓库**
  - 既有应用代码，也内嵌 skills / modes / agent 指南

如果是 `job-tracker` 这类项目，要优先把它当成 **AI 应用样本项目**，不是直接可复用的标准 skill。

### 2. 只提炼模式，不复制表达

严禁：

- 大段照抄 README
- 复述原仓库 prompts / modes / slash command 文案
- 把别人的结构轻微改名后当原创
- 把 fork 项目包装成独立原创方法

允许：

- 抽象产品模块
- 提炼 AI 介入点
- 归纳状态流和数据流
- 形成新的模式卡片和新的 skill 结构

### 3. 输出的是“产品拆解报告”

对于普通应用仓库，不要硬造一个不存在的 skill 来源。应该输出：

- 项目分类与判断依据
- 产品 teardown summary
- AI surface map
- reusable pattern cards
- originality-safe skill draft

## 工作流

### Step 1 - Repo Intake

输入可以是：

- GitHub 仓库 URL
- 本地项目路径
- README / `CLAUDE.md` / `AGENTS.md` 片段

优先读取：

- `README.md`
- `CLAUDE.md`
- `AGENTS.md`
- `GEMINI.md`
- `SKILL.md`
- `.claude/skills/`
- `supabase/`、`vercel.json`、`package.json`、`modes/`、`scripts/`

必要时可调用：

- `scripts/repo_inventory.py`
- `scripts/feature_signal_scan.py`
- `scripts/teardown_report_builder.py`

### Step 2 - Product Structure Map

输出该项目的产品骨架，至少包括：

- 用户入口
- 主要页面 / 模块
- 核心工作流
- 关键状态流转
- 数据层 / 存储层
- AI 能力介入点
- 部署方式

不要只列技术栈；要解释“这些技术栈为什么出现在这个产品里”。

如果用户是在比较两个仓库，要把“共同模式”和“产品哲学差异”分开讲，不要混成一团。

### Step 3 - Agent Surface Audit

专门识别这些面：

- `CLAUDE.md`
- `AGENTS.md`
- `GEMINI.md`
- `.claude/skills/`
- `SKILL.md`
- MCP 配置
- edge functions
- prompt / mode / slash-command 体系

回答：

- 这个项目是如何让 AI 真正参与工作的？
- AI 只负责内容生成，还是进入了业务闭环？
- 是“辅助开发”，还是“产品运行时能力”？

### Step 4 - Reusable Pattern Extractor

把复用价值整理成模式卡片。

每张卡片固定包含：

- **模式名称**
- **样本来源**
- **它解决的问题**
- **最小组成部件**
- **为什么有效**
- **适合迁移到什么新场景**
- **不能直接复制的部分**

示例方向：

- 状态追踪 + 文档上传 + AI 分析
- router skill + modes + profile layer
- agent judgment + confidence + human approval
- second brain + dashboard + personal context accumulation
- portfolio 展示层 + 项目包装逻辑
- 比较两个仓库时的“共同骨架 + 不同策略”

### Step 5 - Originality Builder

在生成“你的个人 skill 草案”时，必须显式说明：

- 借鉴了哪些抽象模式
- 丢弃了哪些原仓库专有内容
- 新 skill 为什么不等于任何一个样本仓库
- 新 skill 的新定位、新输入输出、新用户场景是什么

默认定位：**AI 产品 / agent workflow 拆解与原创复用工作台**

## 输出格式

默认输出一个四段式包：

1. **产品拆解摘要**
2. **AI 介入点地图**
3. **可复用模式卡片**
4. **原创 skill 草案**

如果用户要求更完整版本，再扩展为：

- 分类依据
- 技术信号清单
- 部署与数据层说明
- 风险与不可照搬点

## 示例任务

- “拆解 `job-tracker` 的产品结构和 AI 介入点，告诉我它更像产品还是 skill。”
- “比较 `career-ops` 和 `job-tracker`，重点看 router、profile layer 和运行时 AI 的差异。”
- “从 `matchbook` 里提炼一个 human-in-the-loop approval pattern，要求能迁移到别的业务场景。”
- “把 `job-tracker`、`career-ops`、`alibi-day-tracker` 这些样本重组为一个新的原创 personal skill 草案。”
- “根据这个 portfolio 仓库，告诉我它如何包装项目展示，而不是只列技术栈。”

## 推荐参考文件

- `references/intake-classification.md`
- `references/product-teardown-method.md`
- `references/agent-surface-audit.md`
- `references/reusable-patterns.md`
- `references/originality-rules.md`
- `references/output-templates.md`

## 推荐脚本

- `scripts/repo_inventory.py <repo_path>`
- `scripts/feature_signal_scan.py <repo_path>`
- `scripts/teardown_report_builder.py <repo_path>`

## 默认风格

- 中文优先
- 结论先行
- 强调结构、边界、模式
- 少讲空话，多讲“为什么这样设计”
- 报告要像工作台产物，而不是随手总结
