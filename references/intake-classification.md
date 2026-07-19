# Intake Classification

## 目标

在开始拆解之前，先判断项目属于什么类型。分类错了，后面的分析几乎都会跑偏。

## 一阶分类标签

### 1. 标准 skill 仓库

强信号：

- 根目录存在 `SKILL.md`
- 存在 `.claude/skills/<name>/SKILL.md`
- 存在 `agents/openai.yaml`

常见特征：

- 说明文档围绕“何时触发、如何调用、输出什么”
- 代码量不一定大
- 参考文件多于产品页面

### 2. AI 应用仓库

强信号：

- `src/` / `app/` / `pages/` / `components/`
- `package.json`、`vite.config.*`、`next.config.*`
- 数据库或部署配置，例如 `supabase/`、`vercel.json`

常见特征：

- 面向终端用户
- 有页面、表单、表格、dashboard、上传/下载、认证、状态流
- AI 是功能模块之一，而不是唯一主体

### 3. agent workflow 仓库

强信号：

- `CLAUDE.md`、`AGENTS.md`、`GEMINI.md`
- `modes/`
- slash command 定义
- 批处理脚本、worker、routing 文档

常见特征：

- 更像“操作系统”或“工作流控制台”
- 强调 AI 如何读取上下文、执行不同模式、组织文件与批处理

### 4. 展示型 / portfolio 仓库

强信号：

- 页面以展示项目、个人介绍、案例集为主
- 弱业务逻辑，强视觉包装

常见特征：

- 交互浅
- 数据流简单
- AI 一般不是主能力

### 5. 混合型仓库

判断条件：

- 同时存在应用代码和标准 skill / modes / agent 配置

示例：

- 应用仓库 + 内嵌 `.claude/skills/`
- 前端界面 + MCP / edge functions + workflow docs

## 二阶判断

当出现混合信号时，优先回答：

1. **用户最终在用什么？**
   - 页面产品
   - skill
   - agent workflow

2. **AI 在运行时扮演什么角色？**
   - 内容分析器
   - 路由器
   - 审批辅助
   - 爬取与批处理执行者

3. **项目的主价值在哪里？**
   - 产品体验
   - 工作流编排
   - 通用能力库
   - 展示与包装

## 典型样本

### `job-tracker`

- 优先归类：**AI 应用仓库 / 产品型项目**
- 原因：
  - 有完整前端
  - 有 Supabase、Vercel、Edge Functions
  - 有 AI 解析与分析功能
  - 没有标准 `SKILL.md` 结构

### `career-ops`

- 优先归类：**标准 skill + agent workflow 仓库**
- 原因：
  - 有 `.claude/skills/career-ops/SKILL.md`
  - 有 `modes/`
  - 有 slash-command 路由思维

### `alibi-day-tracker`

- 优先归类：**AI 应用仓库 + 内嵌多个 skill**

### `matchbook`

- 优先归类：**业务自动化 agent 项目 + API reference skill**

### `yewenjin-portfolio`

- 优先归类：**展示型 / portfolio 仓库**

## 输出建议

分类结论应使用这样的格式：

```md
- 主分类：AI 应用仓库
- 次级标签：产品型项目、带 AI 分析模块
- 置信度：高
- 关键依据：`src/`、`supabase/`、`vercel.json`、`CLAUDE.md`
```
