# Before and after examples

Use these as quality bars. Notice that every upgraded prompt names raw inputs, real tools, and an outside judge, and stays focused instead of bloating scope.

## Example 1: Engineering performance task (Depth)

**Original ask:** "Optimize our checkout API so it responds in under 2 seconds."

**Four Depth answers:**
1. Missing rigor: Profile end-to-end latency breakdown (p50, p95, p99) under realistic concurrency instead of eyeballing one handler.
2. Rawest source: Production request traces, slow query logs, and `EXPLAIN ANALYZE` plans, not an anecdotal average.
3. Real instruments: Load generator (`k6` or `hey`), flamegraph profiler, and database query planner.
4. Outside judge: A repeatable load test script that fails unless p99 drops below target with zero error-rate increase and all existing integration tests pass.

**Upgraded prompt:**
> Make the checkout API hit p99 under 200 ms at 50 concurrent users (not just under 2 s average). Start from raw traces, database `EXPLAIN ANALYZE` output, and a CPU flamegraph rather than reading code alone. First test whether the bottleneck is actually the database or serialization/network hops. Write a repeatable load test before changing code, apply the smallest root-cause fixes, and prove the improvement by re-running the load test and the full integration suite.

## Example 2: Recurring bug fixes (Altitude)

**Original ask:** "Fix crash #4812 in the desktop app."

**Upgrade logic:**
- Goal beyond the task: keep the app crash-free without a human triaging each crash one by one.
- Prerequisites: read access to crash reports, mapping from release version to git commit, and a test environment that can reproduce the crash.

**Upgraded prompt:**
> Fix crash #4812, and build a repeatable triage workflow for future crashes. Map the crash stack trace to the exact git commit, write a regression test that reproduces it before fixing, and verify the fix passes on CI. Then document (or script) the exact steps to fetch top crashes, resolve commit SHAs, and generate reproduction tests so future crashes take one command.

## Example 3: Architecture or quarterly review doc (Range + Depth)

**Original ask:** "Write a Q3 engineering review doc from these summary metrics."

**Nouns to verbs:** Not "a review doc." The job is "help leadership catch hidden delivery risks early and reallocate people and budget in 30 minutes."

**Borrowed methods (no role-play):**
- Forensic auditor: reconcile headline velocity numbers against raw git, incident, and support tickets to find contradictions.
- Editor: cut narrative padding so the top three decisions appear on page one with concrete options for and against.
- Red team: test the team's main belief ("slowdown is caused by CI") against raw PR wait-time timestamps.

**Upgraded prompt:**
> Start from raw PR timestamps, incident logs, and commit history rather than the summary sheet. Test our belief that CI is the main bottleneck and report what the raw data actually shows. Identify the three most urgent decisions leadership must make this quarter, with concrete for/against evidence and expected trade-offs for each. Verify every number with a runnable script over the raw exports so any reader can reproduce the table.
