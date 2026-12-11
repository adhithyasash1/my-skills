---
name: raise-ambition
description: >-
  Upgrades a narrow task into a deeper, outcome-level prompt with an outside
  check. Use when an ask feels shallow. Trigger on '/raise-ambition'.
disable-model-invocation: true
---

# Raise ambition

Rewrite a narrow task into a higher-bar prompt that aims at the real outcome, uses expert tools on raw inputs, and verifies the result with an outside check. Do not execute the upgraded task until the user confirms.

## Workflow

1. **Read the task and context.** If working inside a repo or workspace, inspect relevant files, tools, and data sources first so every suggestion is grounded in what exists.
2. **Choose the axes.**
   - If the user named an axis (`altitude`, `depth`, or `range`), focus on that axis.
   - Otherwise, evaluate all three and drop any axis that does not fit (for example, skip Altitude on pure creative work).
   - Skip Speed. Doing the same task faster is already the default.
3. **Apply the moves** for each active axis below.
4. **Check readiness.** List the raw inputs, tools, CLIs, or MCP access the upgraded task needs. State what is missing before anyone runs it.
5. **Present the upgrade and pause.** Give the diagnosis, options, and one ready-to-run prompt. Stop and ask the user which version to run (use `AskQuestion` when offering choices), unless the user explicitly asked to execute immediately.

## The three axes

### 1. Altitude (aim at the outcome, not the task)

Use when the task feeds a meeting, a decision, or a recurring manual chore.

- Ask: what is the goal beyond this task, and what must happen next?
- Upgrade from producing an artifact to driving the decision (options, evidence, trade-offs) or building a durable workflow that removes the human from the loop.
- Name the workflow prerequisites needed to operate at that level (access to crash logs, commit mapping, test environments, or scheduled checks).

### 2. Depth (work like a top expert, verified outside the model)

Use when correctness, performance, or insight matters more than speed. The upgraded prompt must name these four items:

1. **Missing rigor:** What would a top professional do here that the current task does not ask for?
2. **Rawest source:** What raw material would they start from (logs, traces, raw tables, git history, primary specs) instead of pre-digested summaries?
3. **Real instruments:** Which specific tools or methods would they run (SQL, statistical models, profilers, benchmarks, fuzzers, static analyzers) instead of prose or markdown tables?
4. **Outside judge:** What independent check, other than the user or the model, proves the result is right (test suite, holdout dataset, benchmark, linter, simulator)?

Also push on two levers where relevant:
- Set a strict, measurable target instead of a comfortable one (for example, 200 ms instead of 5 s).
- Test the user's stated assumption adversarially against the raw data before building on it.

### 3. Range (borrow methods from other fields)

Use when a task is stuck in one discipline's habits.

- **Nouns to verbs:** Rewrite what the deliverable *is* into what it *does* (for example, "a status deck" becomes "get busy people to spot risk and move resources in 30 minutes").
- **Borrow methods, not personas:** Pick 2 to 4 adjacent fields (such as forensic accounting, investigative journalism, SRE, red-teaming, game design) and name the concrete technique each would run.

For concrete before-and-after rewrites, read [references/examples.md](references/examples.md).

## Output format

Keep the response tight and actionable:

1. **Diagnosis (2-3 lines):** Why the current ask undershoots and which axis gives the biggest lift.
2. **Axis upgrades:** One concrete option per relevant axis, naming the upgraded goal, method, and outside judge.
3. **Recommended prompt:** One copy-pasteable prompt ready to run.
4. **Prerequisites:** Raw data, tools, or access needed so the agent can execute instead of guessing.

## Constraints

- Make the task **deeper or higher-leverage**, never merely bigger (do not add filler sections, extra features, or busywork).
- Name real tools and methods. Never swap in expert vocabulary while keeping shallow work.
- Always include an outside judge. Never let the model grade its own output as the final check.
- Never use persona role-play ("act like a short seller"). Ask for the method ("audit the claim against raw logs and try to disprove it").
- Do not start executing or spawning subagent swarms without user approval.

## Gotchas

- Altitude fails on open-ended creative work and on vague goals with no feedback loop ("make more money"). Drop Altitude in those cases.
- Depth turns into polished fiction if the agent lacks raw data or runnable tools. Call out the missing access explicitly.
- Range fails if you skip the noun-to-verb rewrite. Without verbs, field picks feel arbitrary.
- Do not use this skill when requirements themselves are missing (use `interview-me`) or when converging a raw product idea into an MVP (use `idea-refine`).
