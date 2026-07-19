# FAQ / Troubleshooting

This page answers the questions people are most likely to hit when using `ai-product-teardown-studio` for the first time.

## 1. Why did the repo get classified as an AI app instead of a skill?

Because the project likely has stronger signals for product structure than for skill packaging.

Typical reasons:

- it has `src/`, `app/`, `pages/`, or `components/`
- it includes deployment or database config
- AI appears inside the product workflow instead of only inside `SKILL.md`

The point of this project is to avoid forcing everything into the “skill repo” bucket.

## 2. Why did the repo get classified as mixed?

Mixed classification is expected when a repository combines:

- application code
- workflow docs such as `CLAUDE.md` or `AGENTS.md`
- embedded skills or `.claude/skills/`

That is not a failure. It usually means the repo is product code plus agent operating layers.

## 3. What if a repo has prompts but no visible runtime AI?

Then it may still be:

- a documentation-heavy app repo
- an internal workflow repo
- a mixed repo

Do not assume “prompt file exists” means “AI is part of the live user-facing workflow.”

## 4. The script listed technologies, but the teardown still feels shallow. What is missing?

Usually one of these:

- no explanation of user entry points
- no explanation of state flow
- no distinction between internal AI support and runtime AI
- no originality boundary
- no reusable pattern cards

If that happens, use the report as a draft and deepen the analysis manually.

## 5. How do I tell the difference between internal AI and runtime AI?

Ask:

- does AI only help the developer or operator behind the scenes?
- or does AI change what the user can do inside the product itself?

If it changes the user-facing workflow, recommendation logic, generation pipeline, scoring, or approval path, that is much closer to runtime AI.

## 6. What should I do if two repos look similar?

Do not stop at “same stack” or “same idea.”

Compare:

- entry point
- state transitions
- data ownership
- approval checkpoints
- AI role
- packaging style

Two repos can look similar on the surface but have very different product philosophies.

## 7. Can this project tell me whether I am safe from plagiarism?

No. It can help you think more clearly about originality boundaries, but it is not legal advice and not a plagiarism detector.

Use it to:

- identify reusable structure
- isolate repo-specific wording
- mark what should not be copied

Then rewrite and redesign with real distance from the source.

## 8. What if the sample output sounds too confident?

Treat repo teardown as interpretation, not final truth.

Good practice:

- keep confidence proportional to evidence
- note assumptions explicitly
- separate direct signals from inference

If the repository is sparse, private, or missing key files, the correct answer may be “uncertain.”

## 9. Which file should I read first if I want to learn the method?

Recommended order:

1. `SKILL.md`
2. `references/intake-classification.md`
3. `references/product-teardown-method.md`
4. `references/example-prompts.md`
5. `references/sample-teardown-output.md`

## 10. Which script should I run first?

Start with:

```powershell
python .\scripts\repo_inventory.py "C:\path\to\repo"
```

Then move to:

```powershell
python .\scripts\feature_signal_scan.py "C:\path\to\repo"
python .\scripts\teardown_report_builder.py "C:\path\to\repo"
```

## 11. What counts as a good final output?

A good final output usually includes:

- a clear repo classification
- evidence-backed product structure
- an AI surface map
- reusable patterns
- explicit non-copyable areas
- an originality-safe follow-up concept

If those are missing, the teardown is not finished yet.
