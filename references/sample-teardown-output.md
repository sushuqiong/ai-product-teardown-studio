# Sample Teardown Output

This is a compact example of the kind of output the project aims to produce.

## 1. Product teardown summary

- **Classification**: AI application repo
- **Primary user entry**: dashboard-style web app with document upload and status tracking
- **Core modules**: intake, document management, state tracking, AI analysis, reporting
- **Data layer**: likely managed database plus stored user artifacts
- **Deployment pattern**: frontend hosting plus backend/API functions

## 2. AI surface map

- **Prompt-bearing docs**: `CLAUDE.md` or equivalent runtime/operator instructions
- **Runtime AI entry points**: resume analysis, scoring, summaries, workflow recommendations
- **Operational AI role**: AI is part of the product workflow, not just internal coding help
- **Control layer**: user actions gate important workflow transitions

## 3. Reusable pattern cards

### Pattern: status-tracking plus AI interpretation

- **Problem solved**: users need both operational progress tracking and higher-level interpretation
- **Minimal components**: state model, user upload surface, AI analysis step, persistent summary view
- **Why it works**: AI outputs are attached to user-visible workflow states instead of floating separately
- **Transfer scenarios**: job tracking, manuscript triage, review management, research pipeline routing
- **Do not copy directly**: repo-specific naming, marketing framing, and prompt wording

### Pattern: human review before final action

- **Problem solved**: AI can propose, but users still need oversight for costly or risky actions
- **Minimal components**: confidence signal, suggested action, review checkpoint, approval/rejection outcome
- **Why it works**: it keeps automation useful without pretending the model should make every final decision
- **Transfer scenarios**: accounting automation, research export pipelines, compliance review, publishing workflows
- **Do not copy directly**: exact UI flow labels, repo-specific thresholds, approval copy

## 4. Original skill draft direction

- **New positioning**: AI product teardown workbench for builders who want reuse without copying
- **Target user**: skill creators, product-minded developers, GitHub project learners
- **Default outputs**: classification, structure map, AI surface map, pattern cards, original skill draft
- **Originality boundary**: reuse architecture and workflow logic, not README voice or prompt phrasing

## What makes this output good

- It explains **why** the repo behaves like a product or a skill
- It names where AI is **actually functional**
- It extracts patterns in a reusable way
- It preserves a clear boundary between **inspiration** and **copying**
