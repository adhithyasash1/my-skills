# Quiz and writing rules

## Quiz JSON

Replace `"FILL:quiz"` in the template with a JSON list of exactly 5 items:

```json
[
  {
    "question": "A job fails with a 404. What does `RetryPolicy` do?",
    "correct": "It marks the job failed without a retry",
    "distractors": [
      {"text": "It retries after a 1 second delay", "why": "Only timeouts and 5xx responses are retried."},
      {"text": "It retries at once, up to 3 times", "why": "That was the old behavior, before this change."},
      {"text": "It moves the job to the dead-letter queue", "why": "Dead-lettering happens only after retries run out."}
    ],
    "explanation": "`isRetryable` returns false for 4xx codes, so the policy never schedules a retry."
  }
]
```

- Each item has 2 or 3 distractors. Prefer 3.
- `why` is optional. Use it to name the misconception behind a distractor.
- Wrap code in backticks. The page renders them as `<code>`.
- Inside JSON strings, write `</` as `<\/`. A raw `</script>` ends the script tag early.
- Do not order options. The page places the correct answer in a balanced, seeded random position, and shows answers only after a click.

## Quiz content

- Ask about behavior, causality, contracts, edge cases, or trade-offs. A reader must not answer by matching a copied phrase.
- Medium difficulty: the reader must understand the change, but no trick questions.
- Every distractor is plausible and comes from a real misunderstanding of this change. Good sources: the old behavior, a nearby code path, or a wrong assumption about a contract.
- Keep options alike in length, grammar, specificity, and confidence. The correct one must not be longer, more hedged, or more precise.
- No joke answers, no "all of the above" or "none of the above", and no trivia that the page does not teach.
- The explanation says why the answer is right and points to the behavior or code path.
- Review the 5 questions as a set. Cover different parts of the change. Do not test the same idea twice.

## Writing

- Classic style: the writer shows the reader something true, in plain and concrete words. Aim for the clarity and flow of Martin Kleppmann.
- Each section ends with a sentence that leads into the next one.
- Define jargon the first time it appears. Use a `definition` callout for terms that come back later.
- Use real names from the code: files, functions, and types. Never invent them.
- Use small toy inputs and outputs in Intuition. Show old and new behavior side by side when the comparison helps.
- Separate facts from interpretation. Write "the code does X" only when you read X in the source. Write "this likely exists because Y" for inference.
- Prefer short paragraphs, one idea each. Use HTML lists for lists of things.
