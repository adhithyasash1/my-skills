---
name: explain-diff
description: >-
  Builds an interactive HTML page that explains a diff, branch, commit, or PR,
  with diagrams and a quiz. Trigger on '/explain-diff' or 'explain this PR'.
disable-model-invocation: true
---

# Explain diff

Produce one long HTML page that teaches a specific code change. A beginner can follow it, and an experienced engineer can skip straight to the changed behavior. The page is the deliverable. Do not edit the repository. Save it as a dated file outside the repo. For general topics that are not a code change, use `explainer-page`.

## Workflow

**1. Pin the change.** Use the source of truth the user gives you. If none is given, use the current branch against its base, and state this assumption on the page.
- Branch: `git diff --stat $(git merge-base origin/HEAD HEAD)..HEAD`, then read the full diff. Use `origin/main` if `origin/HEAD` is not set.
- PR: `gh pr view <n> --json title,body,baseRefName,headRefName,files` and `gh pr diff <n>`.
- Commit: `git show --stat <sha>`, then `git show <sha>`.

**2. Investigate.** Read callers, tests, configuration, data models, and docs around the change. Trace the old path and the new path far enough to explain behavior, not just edits. Prefer checked-in tests and examples over speculation. For large diffs, start from `--stat` and group files by concept. Use read-only subagents only when one pass cannot cover the diff.

**3. Plan the narrative.** Decide the story before you write HTML: the problem that motivated the change, how the old system behaved, the smallest useful model of the new behavior, and the edge cases and trade-offs.

**4. Scaffold.** Run:
```bash
python3 ~/.cursor/skills/explain-diff/scripts/scaffold.py <slug>
```
It prints the path, `~/explanations/YYYY-MM-DD-<slug>.html`. Pass `--dir <path>` only if the user names a location. Never write into the repository unless the user asks.

**5. Fill.** Replace each marker in the scaffolded file. Do not read or edit the template's CSS and JavaScript. Use `replace_all` for `FILL:title`, which appears twice.

| Marker | Content |
|---|---|
| `FILL:title` | Short name of the change |
| `FILL:meta` | Source (PR link, branch vs base, or commit) and date |
| `FILL:summary` | 2-3 sentences: what changed and why it matters |
| `<!-- FILL:background -->` | Optional beginner primer, then the narrow background: components, contracts, prior behavior |
| `<!-- FILL:intuition -->` | The core idea with toy inputs and outputs; old vs new when it helps |
| `<!-- FILL:code -->` | Changes grouped by concept in execution order, with `<h3>` per group and `file:line` refs |
| `"FILL:quiz"` | JSON list of 5 questions |

For diagram and callout markup, read [references/components.md](references/components.md). For the quiz format and content rules, and the writing style, read [references/quiz-and-writing.md](references/quiz-and-writing.md). The table of contents builds itself from the `<h2>` and `<h3>` headings.

**6. Validate.** Run the validator and fix every error. Treat warnings as quiz-quality hints.
```bash
python3 ~/.cursor/skills/explain-diff/scripts/validate.py <path>
```
It checks: no unfilled markers, required sections and TOC links, no external assets, `pre` white-space, escaped code, no ASCII box diagrams, and a well-formed 5-question quiz.

**7. Check in a browser.** Run `open <path>`. If a browser tool is available, load the file, answer one question, and confirm the feedback appears and the console has no errors.

**8. Hand off.** Give the absolute path as a clickable link. List what you inspected, and any assumptions or checks you could not run.

## Constraints

- Sections in order: Background, Intuition, Code, Quiz. One continuous page, no top-level tabs.
- Diagrams use the HTML patterns in the components reference. Never use ASCII diagrams. Label arrows and show example values whenever data moves. Give every figure a caption.
- Explain the change, do not dump the diff. Excerpt only the lines that carry the idea.
- Claim only what the source supports. Mark inference as inference.

## Gotchas

- `</script>` inside quiz JSON strings ends the script tag early. Write `<\/script>`, or `<\/` for any closing tag.
- Code with `<`, `>`, or `&` must be escaped inside `<pre>`, or the browser parses it as markup. JSX and HTML diffs hit this most often.
- The quiz engine places the correct answer itself. Never reorder options to hide it.
- The browser tool can leave a stuck highlight overlay that swallows clicks. If a click does nothing, reopen the page in a new tab.
- The Cursor browser tool refuses `file://` URLs. Serve the folder with `python3 -m http.server --bind 127.0.0.1`, or use `open <path>` instead.
