# Product Teardown Method

## 拆解目标

不是总结“它用了什么技术”，而是解释：

- 它给谁用
- 用户如何进入
- 关键动作怎么串起来
- 数据怎么流
- AI 在哪里提升体验或自动化程度

## 标准拆解框架

### 1. 用户入口

先回答：

- 用户从哪里开始？
- 是 URL 输入、文档上传、表格录入、dashboard、还是命令入口？
- 第一次使用时有没有 onboarding？

### 2. 核心模块

提炼 3 到 7 个主要模块，不要把页面菜单机械抄一遍。

优先抓真正承载价值的模块，例如：

- tracker
- documents
- analysis
- scan
- dashboard
- approval
- portfolio showcase

### 3. 核心工作流

用“输入 -> 处理 -> 输出”的格式表达。

例如：

```text
职位 URL -> Firecrawl 抓取 -> LLM 结构化解析 -> 生成岗位记录 -> 进入追踪表
```

或：

```text
银行入账 -> 候选发票匹配 -> agent 推理与置信度 -> 人工一键确认 -> 写回系统
```

### 4. 状态流

如果项目有追踪、审批、任务、求职、申请、处理阶段，就必须明确状态流。

常见问题：

- 状态是否是业务核心？
- 状态是否驱动筛选/排序/提醒？
- AI 是否会影响状态推进？

### 5. 数据层

至少说明：

- 存储层是什么
- 用户文件放哪里
- 核心结构化记录放哪里
- 是否有外部 API / edge function / server action

### 6. AI 介入点

不要只写“用了 LLM”。要拆成动作：

- 抓取后结构化
- 文档对比分析
- 建议生成
- 路由与模式选择
- 置信度判断
- 批量处理

### 7. 部署方式

说明项目是：

- 前端静态部署
- 全栈部署
- 本地 agent workflow
- MCP / CLI / edge function 驱动

## 输出示例

```md
## 产品骨架

- 用户入口：职位 URL 粘贴、文档上传、求职追踪面板
- 核心模块：岗位记录、材料库、AI 分析、统计面板、站点目录
- 关键工作流：URL 解析 -> 岗位入库 -> 文档匹配分析 -> 状态推进
- 状态流：To Research -> To Apply -> Applied -> Interview -> Offer -> Rejected
- 数据层：Supabase 数据库 + 存储桶 + Edge Functions
- AI 介入点：岗位抓取、结构化解析、CV/JD 匹配分析
- 部署：Vercel 前端 + Supabase 后端
```
