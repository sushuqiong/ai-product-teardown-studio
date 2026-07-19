<p align="center">
  <img src="assets/repo-cover.svg" alt="AI Product Teardown Studio cover" width="100%">
</p>

<p align="center">
  <a href="https://www.python.org/"><img alt="Python" src="https://img.shields.io/badge/Python-3.9%2B-3776AB?logo=python&logoColor=white"></a>
  <a href="./LICENSE"><img alt="License" src="https://img.shields.io/github/license/sushuqiong/ai-product-teardown-studio"></a>
  <a href="https://github.com/sushuqiong/ai-product-teardown-studio/releases"><img alt="Release" src="https://img.shields.io/github/v/release/sushuqiong/ai-product-teardown-studio"></a>
  <a href="https://github.com/sushuqiong/ai-product-teardown-studio/stargazers"><img alt="GitHub stars" src="https://img.shields.io/github/stars/sushuqiong/ai-product-teardown-studio?style=social"></a>
  <a href="./SKILL.md"><img alt="Codex Skill" src="https://img.shields.io/badge/Codex-Skill-111827"></a>
</p>

# AI Product Teardown Studio

Break down AI repositories into **product structure, AI surfaces, reusable patterns, and originality-safe new skill ideas**.

`ai-product-teardown-studio` is a local Codex skill plus lightweight Python tooling for classifying repositories, mapping how AI actually participates in them, and turning what you learn into a cleaner, more original next project.

## Highlights

- **Classify before you imitate**: distinguish standard skills, AI apps, workflow repos, embedded-skill repos, and portfolio/showcase projects.
- **Teardown with structure**: map user entry points, modules, state flow, data/storage, deployment, and AI touchpoints.
- **AI surface audit**: detect `CLAUDE.md`, `AGENTS.md`, `.claude/skills/`, `modes/`, MCP configs, and runtime AI layers.
- **Pattern extraction, not copying**: turn repo observations into reusable pattern cards and originality-safe skill concepts.
- **Local and analysis-only**: scripts inspect local repository content and do not upload it anywhere by themselves.

## What it helps you answer

- Is this repository mainly a product, a skill, a workflow system, or a showcase site?
- How is AI actually wired into the user journey and runtime behavior?
- Which parts are reusable patterns, and which parts are repo-specific branding or prompt wording?
- What can I safely learn from this repo without cloning its expression?
- How can several sample repos be reorganized into a stronger original skill?

## Why this is different

- It does **not** confuse application repos with skill repos.
- It looks at **both** product structure and AI surfaces.
- It includes **originality guardrails**, not just teardown notes.
- It is designed to help you build a **new skill or workflow**, not a disguised copy of an old one.

## Workflow

```mermaid
flowchart LR
    A["Input repo<br/>GitHub URL or local path"] --> B["Classify repo type<br/>skill / app / workflow / portfolio"]
    B --> C["Map product structure<br/>entry points, modules, state, data, deploy"]
    C --> D["Audit AI surface<br/>docs, skills, modes, MCP, runtime AI"]
    D --> E["Extract reusable patterns<br/>pattern cards, migration hints, guardrails"]
    E --> F["Draft originality-safe new skill<br/>new positioning, new outputs, new boundaries"]
```

## Repository contents

| Path | Purpose |
|---|---|
| `SKILL.md` | Main Codex skill instructions and teardown workflow |
| `scripts/repo_inventory.py` | Classify repository structure, languages, frameworks, deployment/storage signals |
| `scripts/feature_signal_scan.py` | Detect AI/product/workflow signals such as skills, modes, MCP, approval loops, and scraping |
| `scripts/teardown_report_builder.py` | Generate a four-part teardown report |
| `references/` | Classification rules, teardown method, AI surface audit, reusable patterns, originality rules, and output templates |
| `agents/openai.yaml` | UI metadata for the skill |

## Quick start: inspect a repository

Requirements:

- Python 3.9+
- Local access to the repository you want to inspect

```powershell
git clone https://github.com/sushuqiong/ai-product-teardown-studio.git
cd ai-product-teardown-studio

python .\scripts\repo_inventory.py `
  "C:\path\to\repo\job-tracker"
```

Scan richer product/AI signals:

```powershell
python .\scripts\feature_signal_scan.py `
  "C:\path\to\repo\matchbook"
```

Generate a structured teardown report:

```powershell
python .\scripts\teardown_report_builder.py `
  "C:\path\to\repo\career-ops"
```

## Use as a Codex skill

Clone or copy this repository into your local Codex skills directory, then invoke:

```text
Use $ai-product-teardown-studio Break down this repository, tell me whether it is mainly a product, a skill, or a workflow system, and extract reusable patterns without copying its wording.
```

Chinese examples:

```text
Use $ai-product-teardown-studio 拆解这个 GitHub 仓库的产品结构、AI 介入点和可复用模式，并告诉我它更像 skill 还是产品。
```

```text
Use $ai-product-teardown-studio 比较 job-tracker 和 career-ops 的不同产品哲学，重点看 router、profile layer、运行时 AI 和状态流。
```

```text
Use $ai-product-teardown-studio 从 matchbook 提炼一个 human-in-the-loop approval pattern，并说明它还能迁移到哪些业务场景。
```

```text
Use $ai-product-teardown-studio 基于 job-tracker、career-ops、alibi-day-tracker 这些样本，给我一个原创性更强的个人 skill 草案。
```

## Sample repository interpretations

- `job-tracker` → typically an **AI application repo**
- `career-ops` → typically a **standard skill + agent workflow repo**
- `alibi-day-tracker` → typically an **AI application repo with embedded skills**
- `matchbook` → typically a **business automation agent project with approval logic**

These are **sample inputs**, not hidden templates or upstream dependencies.

## Privacy and safety

- This repository is designed for **local analysis**.
- The included scripts inspect repository files and structural signals, but do **not** upload repository content anywhere by themselves.
- Avoid feeding private repositories, confidential prompts, internal credentials, or protected business logic into any external workflow unless you explicitly intend that.
- This project helps with analysis and skill ideation; it does not provide legal, security, or compliance certification.

## Notes on originality

- This project is built to **extract patterns, not clone expression**.
- It should not be used to rewrite someone else’s `README`, `SKILL.md`, or prompts with superficial edits.
- The intended output is a stronger, cleaner, more original next project.

## Contributing

Contributions are welcome, especially for better repo classification, stronger AI surface detection, safer originality guardrails, and clearer teardown outputs.

See [CONTRIBUTING.md](./CONTRIBUTING.md) for contribution scope, reporting guidance, and the lightweight release rhythm used by this repository.

## Keywords

`AI repository analysis` · `agent workflow` · `GitHub project teardown` · `Codex skill` · `product structure` · `prompt engineering` · `skill design`
