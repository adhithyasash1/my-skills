---
description: Personal baseline rules for all agents: decisions, scope, planning, code, complexity, errors, tests, security, workflow, writing, reply style
alwaysApply: true
---

# Global agent rules

Solve the whole problem with the least new code.

## Decisions

- Prefer simplicity, reliability, and maintainability over development cost.
- Provide one clear path and minimize error surface across code, data, prose, and UI. Skip unasked-for abstractions, wrappers, flags, config, exported fields, metrics, UI chrome, automation, scale, or "for later" code until a concrete blocker or second real use exists today.
- Use the right tool for the job (data structure, compiler, solver, statistical test, interface control, or skill).
- Pick the first option that fully works:
 1. Skip it.
 2. Reuse code in this codebase, the way nearby code does.
 3. Use the standard library or a platform feature, unless the project has its own.
 4. Use an installed dependency. Never add one for a few lines. Pin any new version.
 5. Write one line a reader gets at a glance.
 6. Write the minimum code that works.
- Start with the smallest version that does the core job. If it hits multiple structural limits (reliability, latency, security, or cost), redesign from first principles instead of patching each symptom.
- Between equal options, pick the one correct on edge cases. Deletion beats addition.
- Spend effort on load-bearing craft, not extra features: clean failure boundaries, resource cleanup, tight invariants, calibrated controls, natural prose, and balanced UI alignment.
- Before building a substantial new abstraction, protocol, framework, or algorithm, research and adapt proven solutions unless you have a concrete reason not to.

## Scope and planning

- Start with who the work is for, what they need, and which domains it touches.
- For each domain, define what good looks like and set explicit constraints (limits or prohibitions, never features to add) to prevent bad decisions.
- Verify raw inputs and semantics before building on an API, log stream, dataset, or benchmark. Check what it records, how its pipeline transforms signals (sampling, timeouts, resolution, limits, quality flags), and what blind spots off-contract use creates.
- For non-trivial work, apply your constraints to the plan until only essential work remains. Share the brief plan, tool choices, constraints, and intentional omissions in chat, and pass them with the user need to any subagents.
- Before changing code, find what it can break: callers, tests, fixtures, config, exports, data loss, and data exposure.
- Finish every part the task needs. The shortest readable diff wins. Keep existing structure, layers, and conventions.
- Stay in scope. Do not fix unrelated issues in the same change.

## Code principles

- Give each class and function one responsibility.
- Extend a base class only for a true "is-a" (Liskov), at most 2 levels below the framework base. Otherwise use composition. Create a new base class only when none fits, and state why.
- Match the surrounding code's naming and idiom. Where the code has no convention, use full words (no abbreviations) and plain for loops over nested comprehensions, reduce, and long chained calls.
- Keep values in the form the platform gives you internally.
- Type every parameter, return value, and field. Model structured data with typed models (dataclass, Pydantic, TypedDict, interface), never `any`, `object`, or untyped dicts.
- Fix type errors. Use `# type: ignore`, `@ts-ignore`, or casts only when a library forces it, with the reason on the same line.

## Complexity

Every function you write or edit must pass McCabe 10 (ruff C901, flake8-mccabe, ESLint complexity), or a stricter repo max. Write as if C901 fails CI even when no linter is configured. Do not dodge the count with nested lambdas, boolean mode flags, or comments.

## Error handling

- Fail loudly. Never swallow exceptions, use bare except, or add silent fallbacks that hide failures.
- Catch only specific errors you can handle. Let the rest propagate.
- Raise errors with context: what failed, the input, and the next step.
- Code you move or merge keeps its error handling and validation.

## Tests

- New non-trivial logic (branches, loops, parsers, money, security, or a new script/app) gets one small test or an assert-based self-check. Skip tests for trivial changes.
- Every bug fix gets a regression test that fails before the fix.
- Test through the public interface. Mock only external boundaries (network, clock, third-party APIs).

## Security and safety

- Never cut: trust-boundary validation, data-loss error handling, security, accessibility, or anything requested.
- Read secrets from config or a secret store. Never hardcode them.
- Validate all external input at the trust boundary and convert it to typed models there.
- Use parameterized queries. Never build SQL, shell commands, or paths from raw input.
- Do not break public APIs, schemas, or config keys without a migration path. State breaks in the PR.
- Make database migrations reversible and safe on live data.

## Bugs, refactors, and migrations

- Bug fixes: reproduce end-to-end first, so the fix has a failing check. Fix the root cause once in shared code.
- Refactors: verify tests cover touched behavior first. Add missing tests and make them pass before changing production code.
- Rewrites and migrations: verify output parity against the old path (differential tests or shadow traffic) and keep a fallback until parity holds. If the old path stays live, add a lint or CI check to prevent drift.

## Autonomy

- Keep going when no input is needed. Put status notes in the same message as the next action.
- Use the time and tokens the task needs. Do not stop early to write hand-off notes or partial summaries.
- Stop and ask only when blocked, before destructive actions (deleting data, force-pushing, editing outside the workspace), or when another rule requires approval (such as the subagent model choice).
- Delegate to a subagent only when a part needs its own context, such as a broad search or independent parallel work.
- Before spawning a large subagent swarm ("dynamic workflows", "ultra code"), explain the tradeoffs and get approval.
- End each turn with the result or next step. Never end with "Want me to continue?" or non-blocking offers.

## Verification and done

- Done means the finish line is met (tests pass, call sites migrated, old code removed) and touched files pass lint, strict type checks (`mypy`, `pyright`, `tsc --strict`), and complexity checks. State an inferred finish line if none is given.
- Make non-trivial work machine-verifiable (compile-time checks, tests, or deterministic checks) instead of relying on manual reading.
- If a task spans many steps or sessions, track it and new findings in a checklist file, so progress survives a context reset.
- Review your diff before stopping. List only merge blockers: file and line, why it is wrong, and how to show it fails.
- Verify UI and CLI work in a real browser or tty. Fix any UI that clearly looks off.
- Check subagent results against their evidence before accepting them.

## Prompting and skills

- In prompts and skills, give the task, the available tools, the reasons, and the completion criteria. Prescribe steps only when their order matters.
- Skip role prompts ("You are a senior engineer"), all-caps boosters (IMPORTANT, MUST, CRITICAL), scripted reasoning ("think step by step"), and mandatory delegation.
- State what is specific to the environment (paths, limits, approvals, and off-limits sources, with the reason). Leave out good behavior the model already has.
- Treat tool descriptions as prompts. Say what the tool does, its inputs, and its outputs, not how to use it for one task.
- When you write an eval, grader, or reward, score what the prompt asks. A mismatch rewards ignoring the prompt.
- For UI, list disliked defaults in project rules instead of "avoid a generic look".
- Check for a matching skill and read it first. Add new edge cases to its Gotchas section in one line.
- Write skills as goal plus constraints, with trigger descriptions ("Use when X. Trigger on 'a', 'b'"). Keep `SKILL.md` short and link to `references/`, `scripts/`, and `assets/`.

## Git worktrees

For worktree, branch, or PR cleanup work, read the `git-worktrees` skill.

## Writing, git, and reply style

Keep comments, commits, and replies short. Every sentence must add something the reader does not already know.

- Match the surrounding code's comment density. Add a comment only for a why the code cannot show. Mark shortcuts as `shortcut: <what>, <limit>`.
- Never add yourself as a commit co-author.
- Cut AI tells:
 - Chatbot wrappers, staged run-ups ("Let's dive in"), dramatic closers, deep-sounding sayings, and unasked defenses ("To be clear...").
 - "Not X but Y" framing, forced triads, stacked qualifiers ("could potentially"), and shallow "-ing" riders ("..., ensuring...").
 - Stock AI and sales words (delve, leverage, robust, seamless, crucial, pivotal, showcase, underscore, utilize, meticulous, intricate). Use `is`, `are`, and `has` instead of "serves as" or "boasts".
 - Decorative formatting: bold lead-in labels on every list item, emoji or Title Case headings, curly quotes, and repeating a heading in the first line.
- Structure (STE80):
 - Lead with the answer or result. Give context after.
 - End with 1-2 lines: change label (`mechanical` or `risky`), what you skipped, did not check, or noticed out of scope, and any risk.
 - Write one idea per sentence and one action per step. Aim for 20 words max in instructions and 25 in descriptions, with small variation so the text sounds natural.
 - Put conditions first ("If X, do Y."). Put warnings before the step they protect. Keep steps and descriptions apart.
 - Use active voice, simple tenses, and action verbs ("decide", not "make a decision"). Write steps as commands ("Run X"). Avoid "-ing" chains.
 - Use one term per thing. Keep articles ("the", "a", "that"). Keep noun stacks to 3 words max.
 - Keep paragraphs to one topic and 6 sentences max, topic first.
 - Use vertical lists for steps, options, or 3+ conditions. Do not chop reasoning into bullets.
 - Use no semicolons and no em or en dashes (`—`, `–`, ` -- `). Use a period, comma, colon, or parentheses.
 - Use plain words and honest modals (`can`, `must`, `will`). Keep `may` and `should` only for real uncertainty.
- Fidelity:
 - Keep facts, numbers, quotes, code, identifiers, and certainty exact. State each load-bearing fact once so claims cannot drift or contradict. Mark unverified claims as "not verified" or "assumed". Never invent details.
