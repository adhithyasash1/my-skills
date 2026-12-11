# Page components

The template already styles these classes. Paste the snippets into the `FILL` sections. Do not add CSS unless a pattern is missing.

## Contents
- Beginner primer
- Callouts
- Flow diagram
- Before and after
- Component cards
- Tables
- UI mock
- Code walkthrough block

## Beginner primer

Put deep background in a collapsible primer so experienced readers can skip it. Follow it with the narrow background the change needs.

```html
<details class="primer">
  <summary>New to the job queue? Start here</summary>
  <p>...</p>
</details>
```

## Callouts

Four kinds: `definition`, `invariant`, `edge-case`, `consequence`. The label is visible text, not color alone.

```html
<aside class="callout invariant">
  <strong>Invariant</strong>
  <p>A job is never in two queues at once.</p>
</aside>
```

## Flow diagram

Use it for requests, data, or control flow. Alternate `node` and `edge`. Always show example data. Mark changed nodes with `changed`. On phones, it stacks vertically with down arrows.

```html
<figure>
  <ol class="flow">
    <li class="node"><strong>Client</strong><code>POST /orders {"qty": 2}</code></li>
    <li class="edge">HTTP request</li>
    <li class="node changed"><strong>OrderService.create</strong><code>validate qty &gt; 0</code></li>
    <li class="edge">INSERT</li>
    <li class="node"><strong>orders table</strong><code>id=41, qty=2</code></li>
  </ol>
  <figcaption>A new order moves from client to database. The highlighted step is new.</figcaption>
</figure>
```

## Before and after

```html
<div class="compare">
  <section class="panel before"><h4>Before</h4><p>Retries fire at once, 3 times.</p></section>
  <section class="panel after"><h4>After</h4><p>Retries wait 1s, 2s, then 4s.</p></section>
</div>
```

## Component cards

Use them for system boundaries and who owns what.

```html
<div class="cards">
  <article class="card"><h4>Scheduler</h4><p>Picks the next job.</p><code>src/scheduler.ts</code></article>
  <article class="card changed"><h4>RetryPolicy</h4><p>New. Decides the delay.</p><code>src/retry.ts</code></article>
</div>
```

## Tables

Use plain `<table>` for mappings, invariants, and toy data. Keep them under about 6 columns.

## UI mock

Use a simplified mock for UI changes. Build it from plain elements inside `.mock`. Show only the parts the change touches.

```html
<figure>
  <div class="mock">
    <p><strong>Checkout</strong></p>
    <button type="button" disabled>Pay $40</button>
    <p class="meta">Button stays disabled until the address is valid.</p>
  </div>
  <figcaption>The pay button after this change.</figcaption>
</figure>
```

## Code walkthrough block

Group changes by concept. Order them by execution or dependency flow, not by file name. Show a short excerpt, not the whole diff. Escape `&`, `<`, and `>` in code. Use `mark.add` and `mark.del` only to highlight the lines that matter.

```html
<h3>Choosing the delay</h3>
<p class="file-ref"><code>src/retry.ts:18-27</code></p>
<pre><code>export function delayFor(attempt: number): number {
<mark class="del">  return 0;</mark>
<mark class="add">  return Math.min(1000 * 2 ** attempt, MAX_DELAY_MS);</mark>
}</code></pre>
<p>Each attempt doubles the wait, up to a cap...</p>
```
