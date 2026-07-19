# Reusable Patterns

## 模式卡片模板

每个模式卡片都用同一模板，避免一会儿讲产品，一会儿讲代码，一会儿讲感想。

```md
### 模式名称
- 来源样本：
- 解决的问题：
- 最小组成部件：
- 为什么有效：
- 可迁移场景：
- 不能直接复制的部分：
```

## 推荐优先提炼的模式

### 1. 状态追踪 + 文档管理 + AI 分析

- 来源样本：`job-tracker`
- 解决的问题：
  - 让“记录”不只是表格，而是可分析、可排序、可决策的工作台
- 最小组成部件：
  - 结构化记录
  - 状态字段
  - 文档上传
  - AI 分析入口

### 2. Router Skill + Modes + Profile Layer

- 来源样本：`career-ops`
- 解决的问题：
  - 把很多动作统一到一个入口下，再按模式路由
- 最小组成部件：
  - 顶层 router
  - 子模式文档
  - 用户画像 / profile 层

### 3. Agent Judgment + Confidence + Human Approval

- 来源样本：`matchbook`
- 解决的问题：
  - AI 可以先判断，但最终由人确认高风险动作
- 最小组成部件：
  - 候选匹配
  - 推理说明
  - 置信度
  - 人工确认按钮

### 4. Second Brain + Dashboard Accumulation

- 来源样本：`alibi-day-tracker`
- 解决的问题：
  - 把长期上下文、记录和自定义视图累积起来

### 5. Portfolio Packaging Layer

- 来源样本：`yewenjin-portfolio`
- 解决的问题：
  - 不是做功能，而是把项目“讲清楚、摆好看、显得可信”

## 模式重组建议

生成原创 skill 时，不要按仓库一对一映射。

推荐做法：

- 从 `job-tracker` 抽“产品模块组织”
- 从 `career-ops` 抽“router + modes + profile”
- 从 `matchbook` 抽“人机协同审批”
- 从 `portfolio` 抽“项目展示和输出包装”

最后形成一个新 skill 的新用户价值，而不是“把四个仓库拼在一起”。
