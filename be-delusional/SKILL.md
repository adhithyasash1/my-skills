---
name: be-delusional
description: >-
  Escalates an engineering task by 10x to 100x, locked to a hard invariant and
  a machine check. Trigger on '/be-delusional' or '10x this'.
disable-model-invocation: true
---

# Be delusional

Turn a tame engineering prompt into an order-of-magnitude target locked to a strict invariant and an independent check. Bold targets force algorithmic and structural redesign instead of small local tweaks. Do not start editing code until the user confirms.

## Input

Use the text after `/be-delusional`. If none is given, use the user's latest task in this chat. If there is no task, ask for one in one line and stop.

Inside a repository, inspect the target files, tests, benchmarks, or git history briefly first so the target uses real numbers and real paths.

## Gate before escalating

Check two blockers before pushing the target:

1. **No judge, no leap.** Every bold target needs a machine-checkable judge (benchmark plus edge-case tests, full test suite, property-test generator, fuzzer, or model checker). If no judge exists, make "build the judge first, before touching production code" step 1 of the rewritten prompt. If no judge can be built, warn the user and do not escalate blindly.
2. **Check headroom.** Order-of-magnitude targets win big when an algorithmic or architectural gap exists. When code is already near its hardware, I/O, or language limit, a 100x ask adds complexity for a small gain. If headroom looks small, say so directly and either lower the target or switch to a better mode (such as deletion or invariant checking).

## Four escalation modes

Pick the sharpest mode for the task, or pair a leap mode with a verification mode:

1. **10x-100x leap:** Push a measurable metric (latency, throughput, memory, cost, build time, bundle size) far past tuning range.
2. **Radical subtraction:** Delete 50%+ of code, dependencies, config, or layers while keeping every required behavior.
3. **Total systematization:** Sweep the whole history or surface (every bug fix in `git log`, every endpoint, every config flag) into permanent property tests or automated checks.
4. **Exhaustive proof or counterexample:** Extract implicit invariants and prove them with a solver or model checker, or produce concrete counterexamples.

For concrete templates and stopping rules for all four modes, read [references/playbooks.md](references/playbooks.md).

## Workflow

Give these four items in the reply, before the prompt:

1. **Tame ceiling:** What local tweak the current request invites.
2. **Escalation mode and target:** One concrete number (`10x`, `100x`, `50%` deleted, `0` remaining) or universal quantifier (`every`, `all`).
3. **Hard invariant:** What cannot break, regress, or silently drop edge cases.
4. **Proof bar and honest floor:** The exact check that proves success, plus the evidence required to prove the real ceiling if the full target hits a hard limit (so the agent stops with a verified win instead of bloated code or shortcuts).

## Output format

1. The four short answers above (plus any headroom or missing-judge warning).
2. One fenced block containing the rewritten prompt, ready to copy or run. It must name the target, the baseline source, the hard invariant, the judge, and the honest-floor stopping rule.

Stop after presenting the prompt unless the user explicitly asked to run it now.

## Constraints

- Escalate the **same axis** by an order of magnitude. Never bolt on unrelated features or scope creep.
- Ban vague words ("much faster", "cleaner", "world-class"). Use numbers, universal scope, or formal criteria.
- Never allow cheating: no weakening tests, no deleting assertions, no caching fixed inputs, no ignoring edge cases.
- Reject complexity bloat that buys a tiny gain. Require a simplicity check against the baseline.

## Gotchas

- Testing shows "100x faster" beats "faster" dramatically when a better algorithm exists, but produces 2-4x more code and longer wait times on already-tight code. Always check headroom first.
- Half of the pattern is verification (property tests and invariant proofs). Pair every aggressive speed or deletion ask with a strict test or proof net.
- Do not use this skill on routine small patches, vague product ideas (`idea-refine`), unclear requirements (`interview-me`), or broad Altitude/Range reframing (`raise-ambition`).
