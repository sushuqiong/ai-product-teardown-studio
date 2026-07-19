# Release Process

Use this lightweight process when publishing a new version of `ai-product-teardown-studio`.

## 1. Update project files

- update `README.md` if the user-facing workflow changed
- update `CHANGELOG.md`
- update any new or changed files under `references/`, `scripts/`, or `assets/`

## 2. Prepare release notes

Start from:

- `.github/release-template.md`

Replace:

- `{project_name}`
- `{version}`
- the placeholder bullets

Keep the final release description short, concrete, and user-facing.

## 3. Structure to preserve

A good release note for this repo usually includes:

1. one-sentence summary
2. highlights
3. added
4. improved
5. fixed
6. who this helps
7. recommended next step

## 4. Good style for this repo

- focus on practical value
- name the files or docs that were added
- avoid vague phrases like “misc improvements”
- keep roadmap talk minimal
- write for people landing on the repo page, not only for maintainers

## 5. Example command flow

```powershell
git add .
git commit -m "Describe the release work"
git push origin main
gh release create vX.Y.Z --title "vX.Y.Z - Short release title" --notes-file release-notes.md
```

Or update an existing release:

```powershell
gh release edit vX.Y.Z --title "vX.Y.Z - Short release title" --notes-file release-notes.md
```
