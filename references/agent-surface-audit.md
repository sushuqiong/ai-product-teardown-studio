# Agent Surface Audit

## 目标

识别一个项目到底是“AI 辅助开发”，还是“AI 真正参与产品运行”。

## 重点检查对象

### 文档类

- `CLAUDE.md`
- `AGENTS.md`
- `GEMINI.md`
- README 中的 AI/agent 使用说明

### Skill / workflow 类

- `SKILL.md`
- `.claude/skills/`
- `modes/`
- commands / slash commands

### 运行时类

- MCP 配置
- edge functions
- worker / batch / pipeline 脚本
- prompts / parser / analysis modules

## 审计问题

### 1. AI 是用来“开发项目”还是“驱动项目”

分清：

- **开发辅助**
  - 文档指导 AI agent 怎么改代码
- **运行时能力**
  - 用户输入后，AI 真正执行解析、评分、推荐、判断

很多仓库两者兼有，必须分层表达。

### 2. 项目如何给 AI 提供上下文

检查是否存在：

- profile / user context files
- shared prompt / modes
- domain-specific references
- routing tables

### 3. 项目如何把 AI 接入业务流程

检查是否存在：

- 文档上传后触发分析
- URL 抓取后触发结构化
- 批量任务
- 人机协同审批
- 置信度机制

### 4. 项目如何约束 AI

优先找这些边界：

- 强制人工确认
- 评分阈值
- 不自动提交
- 不写入不可回滚系统
- 结构化 JSON / schema 校验

## 输出建议

输出不只列文件名，而是总结成：

```md
## AI 介入点地图

- 开发层：
  - `CLAUDE.md` 定义了仓库级工作方式
  - `.claude/skills/` 提供可调用 skill

- 运行时层：
  - edge function 负责岗位 URL 解析
  - LLM 负责材料与 JD 匹配分析

- 控制层：
  - profile / modes 负责路由和个性化
  - human-in-the-loop 负责最终确认
```
