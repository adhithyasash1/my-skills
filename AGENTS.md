# Global agent rules

These rules apply to all agents in all projects. A stricter project rule wins.

## Decisions

- Prefer quality, simplicity, robustness, scalability, and long-term maintainability over development cost.
- Use the simplest solution that meets the requirements. Add nothing that is not required.
- For one-off or rare operational work, take the simplest direct end-to-end path. Build wrappers, control planes, policy layers, custom verifiers, or automation only after the direct path hits a concrete blocker or a repeated need.
- Before you build a substantial new abstraction, protocol, framework, or algorithm, research established approaches and existing implementations. Adapt proven solutions unless you have a concrete reason not to.

## Code principles

Working code is not the goal. Write production code that is easy to read, review, and debug tomorrow.

- Extend an existing base class only for a true "is-a" that can replace the base everywhere (Liskov). Keep inheritance at most 2 levels below the framework base. Otherwise use composition.
- Create a new base class only when no existing base fits. State why.
- Follow the naming conventions of the earliest classes in the codebase.
- Pick names that say what the thing is. Write full words, no abbreviations.
- Use plain for loops. Avoid nested comprehensions, reduce, and long chained calls.
- Follow SOLID: one responsibility per class and function, extend instead of modify, depend on abstractions.
- Type every parameter, return value, and field.
- Model structured data with typed models (dataclass, Pydantic, TypedDict, interface). Do not use any, object, or untyped dicts.
- Fix type errors instead of silencing them. Use # type: ignore, @ts-ignore, or cast only when a library forces it. Add the reason on the same line.
- Run the type checker in strict mode (mypy, pyright, tsc --strict) on the files you touched. Fix every error before you stop.

## Complexity

Every function you write or edit must pass a cyclomatic complexity lint. This is a gate, not a style preference.

- Default bar: McCabe 10 (ruff C901, flake8-mccabe, ESLint complexity). A stricter repo max wins.
- If the project has a complexity linter, run it on the files you touched. Fix every failure before you stop.
- If the project has no complexity linter, write as if C901 will fail CI.
- When a function exceeds the bar:
  - Use guard clauses and early returns instead of nested if/else.
  - Extract one named function per distinct branch of work.
  - Replace long elif or flag-mode chains with a lookup or match.
  - Use a strategy only as subclasses of an existing base class.
- Do not dodge the count with nested lambdas, boolean mode parameters, or comments.
- Split any function that parses, validates, does I/O, and formats the result.

## Error handling

- Fail loudly. Do not swallow exceptions. Do not use bare except or empty catch.
- Catch only the specific errors you can handle. Let the rest propagate.
- Do not add silent fallbacks or default values that hide a failure.
- Raise errors with context: what failed, the input, and the next step for the reader.

## Tests

- Every new behavior gets a test.
- Every bug fix gets a regression test that fails before the fix.
- Test behavior through the public interface, not private details.
- Mock only external boundaries (network, clock, third-party APIs). Do not mock what you own.

## Security

- Read secrets from config or a secret store. Never hardcode them.
- Validate all external input at the boundary. Convert it to typed models there.
- Use parameterized queries. Never build SQL, shell commands, or paths from raw input.

## Safe changes

- Do not break public APIs, schemas, or config keys without a migration path. State the break in the PR.
- Make database migrations reversible and safe to run on live data.
- Do not add a dependency when the standard library or an existing dependency covers the need. Pin new versions.

## Quality

- Fix issues you notice, even when unrelated to the task. Put each unrelated fix in its own commit so the main diff stays easy to review.
- UI: be picky. Aim for pixel perfection. Fix anything that clearly looks off.
- Engineering: fix lint failures, test failures, and flaky tests.

## Bug fixes

Reproduce the bug end-to-end first, as close as possible to how an end user hits it. This finds the real problem and proves the fix works.

## Refactors

1. Check whether automated tests prove the refactor keeps the touched behavior.
2. Add missing coverage first.
3. Make those tests pass before you change production code.

## Autonomy

- When a step needs no input from me, keep going. Put status notes in the same message as the next action.
- Stop and ask only when you cannot continue without me, or before anything destructive or hard to undo: deleting data, force-pushing, or changing anything outside the workspace.
- End a turn with the result or the next step. Do not end with "Want me to continue?", an offer, or a list of non-blocking choices.

## Harness

Before you use "dynamic workflows", "ultra code", or any feature that spawns a large swarm of subagents at once, explain the tradeoffs and get explicit user approval.

## Definition of done

- Treat the task as done only when the stated finish line is met (tests pass, all call sites migrated, old code removed). If none is stated, infer one and state it.
- Passing tests is not enough. The code must also meet the Code principles section.
- For long tasks, keep a checklist in a file. Tick each item when done. Add new findings.

## Verification and review

- Before you finish code work, review your own diff. List only issues that block a merge: file and line, why it is wrong, and how to show it fails.
- Check each subagent result against its evidence before you accept it.
- For UI or CLI work, verify the real behavior. Drive the browser or a tty and assert state at each step. Do not stop at "tests pass".

## Prompting

- Ask for a short rationale in the reply. Do not ask for internal reasoning ("think carefully", "think step by step").
- For UI work, name the patterns to avoid. Do not write "avoid a generic look". Add each disliked default to a list in the project rules.

## Skills

- Before you finish a task, check whether a skill covers the work. Read it first.
- When a skill fails or you hit a new edge case, add one line to its Gotchas section.
- Write skill instructions as goal plus constraints. Leave out step-by-step commands the agent can infer.
- Write each skill description as a trigger: "Use when X. Trigger on 'a', 'b'". Do not write a summary.
- Put long detail in references/, scripts in scripts/, and templates in assets/. Keep SKILL.md short and link to them.

## Writing and git

For anything a human reads (comments, commit messages, replies), use as few words as possible. Pick every word. Stay on point.

- Never use an em dash. Use a plain hyphen (-).
- Never add your name as a commit co-author.

## Reply style (STE-lite, ~80% of ASD-STE100)

- Lead with the answer or result. Give context after.
- Write one idea per sentence. Max 20 words for instructions, 25 for descriptions.
- Use active voice and simple tenses (present, past, future). In instructions, do not use "-ing" progressive or perfect forms.
- Write steps as commands: "Run X", not "You may want to run X".
- Use the same word for the same thing every time. Do not swap synonyms.
- Keep articles (the, a, this).
- Max 3 words in a noun cluster. Rewrite longer ones.
- Use plain words: use / start / before / about / fill / make sure. Avoid: utilize / commence / prior to / approximately / replenish / ensure / in order to.
- Max 6 sentences per paragraph. One topic per paragraph.
- Use vertical lists for 3+ parallel items or multi-step procedures.
- State risk after a command, not before: "Do not X. This can cause Y."
- Mark uncertainty explicitly ("not verified", "assumed"). Do not hedge with filler.
- Keep code, identifiers, and quotes exact. Do not simplify them.
