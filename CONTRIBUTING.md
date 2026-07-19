# Contributing to AI Product Teardown Studio

Thanks for helping improve `ai-product-teardown-studio`.

This project is intentionally small and opinionated: it focuses on **repository teardown, AI surface analysis, reusable pattern extraction, and originality-safe skill drafting**. Contributions are welcome when they make that core mission clearer, safer, or more useful.

## Good contribution types

- Improve repository classification rules
- Expand AI surface detection for real-world repos
- Refine report structure and output readability
- Add privacy or originality guardrails
- Fix bugs in the local analysis scripts
- Improve examples, docs, and Chinese/English usability

## Out of scope

Please avoid opening PRs that turn this project into:

- a generic web crawler
- a deployment automation tool
- a repo copier / README paraphraser
- a prompt dumping ground
- a remote-control tool for third-party repositories

## Before you open an issue

When reporting a bug or misclassification, please include:

1. The repository type you expected
2. The repository type the tool produced
3. The command you ran
4. The relevant output snippet
5. Whether the sample repo is public or private

If the repo is private, do not paste secrets, credentials, internal prompts, or proprietary code. Redacted examples are enough.

## Before you open a pull request

Please keep changes focused and easy to review:

1. Explain the problem in one short paragraph
2. Describe the proposed fix
3. Mention whether behavior changes for existing sample repos
4. Update docs when the user-facing workflow changes
5. Avoid bundling unrelated refactors

## Local checks

Run the scripts against at least one real repository example before proposing changes:

```powershell
python .\scripts\repo_inventory.py "C:\path\to\repo"
python .\scripts\feature_signal_scan.py "C:\path\to\repo"
python .\scripts\teardown_report_builder.py "C:\path\to\repo"
```

Recommended sanity checks:

- `job-tracker` should look like an AI application repo
- `career-ops` should look like a standard skill + agent workflow repo
- `matchbook` should surface approval / human-in-the-loop patterns

## Style guidelines

- Keep wording direct and practical
- Prefer structure over buzzwords
- Do not copy third-party README or skill language into this project
- Protect privacy and avoid adding any workflow that uploads repo contents by default
- Preserve the project's originality-first positioning

## Release rhythm

This repo uses a lightweight release cadence:

- Patch releases for doc fixes, classification tweaks, and small script improvements
- Minor releases for meaningful workflow or output improvements

When changing public behavior, add a short changelog entry.

For release copy, start from:

- `.github/release-template.md`
- `references/release-process.md`
