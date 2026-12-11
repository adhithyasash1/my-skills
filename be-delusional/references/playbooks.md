# Playbooks for the four modes

Adapt the matching template with real file paths, commands, and baseline numbers from the repository.

## 1. 10x-100x leap

**Best for:** Slow loops, quadratic scans, heavy queries, cold starts, high token or cloud bills.

**Template:**
> Make `<target>` at least `100x` faster on `<realistic workload>` (current baseline: `<measured time>`).
> First build a reproducible benchmark with edge cases (empty inputs, tiny inputs, huge inputs, ties, malformed rows) and lock the current behavior with tests.
> Profile to find the algorithmic or architectural bottleneck instead of tweaking micro-details.
> Hard invariant: every existing test and every new edge-case test must pass with identical outputs. No caching of benchmark inputs, no dropped edge cases.
> Honest floor: if a true hardware or I/O wall caps speedup below 100x, show the profiler breakdown proving the wall and stop before adding fragile complexity for marginal gains.

## 2. Radical subtraction

**Best for:** Bloated modules, over-abstracted wrappers, legacy glue, heavy dependency trees.

**Template:**
> Delete at least 50% of the code (or dependencies) in `<target path>` without breaking any public contract or observable behavior.
> Before deleting, verify the test suite covers all callers and edge cases. Add missing characterization tests first and confirm they pass.
> Remove dead layers, redundant indirection, and unused config rather than golfing readable code into unreadable one-liners.
> Hard invariant: all public APIs stay intact, all tests and strict type checks pass, and readability improves (no McCabe complexity increases).
> Report lines deleted, files removed, and any dead abstractions still blocked by external callers.

## 3. Total systematization

**Best for:** Recurring regressions, bug-prone parsers, state machines, permission checks, API handlers.

**Template:**
> Inspect the full `git log` for bug-fix commits in `<target path>` (look for fix, bug, regression, edge case, crash).
> Group the root causes into general behavioral properties rather than one-off examples.
> Turn every root cause into a runnable property-based test (using the repo's property testing tool, such as Hypothesis, fast-check, or proptest) that fails if the bug returns.
> Hard invariant: every new property test must run fast in CI, shrink cleanly on failure, and verify the real public interface without mocking internal logic.
> Report the count of historical bugs inspected, properties added, and any new bugs exposed while running the new properties.

## 4. Exhaustive proof or counterexample

**Best for:** Concurrency, distributed state, money or ledger math, auth rules, serialization round-trips, caching protocols.

**Template:**
> Extract every implicit invariant in `<target module>` (ordering, conservation, idempotency, monotonicity, auth boundaries, state transitions).
> List each invariant explicitly with the exact files and lines that rely on it.
> For each invariant, either prove it with a runnable check (model checker, SMT solver, exhaustive state-space test, or targeted fuzzer) or produce a concrete minimal counterexample that breaks it.
> Hard invariant: do not claim an invariant holds from code reading alone. Mark every item as PROVEN (with tool output), COUNTEREXAMPLE FOUND (with failing test), or UNVERIFIED (with what tool is missing).
