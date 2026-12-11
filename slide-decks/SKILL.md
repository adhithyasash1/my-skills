---
name: slide-decks
description: >-
  Builds and polishes slides and speaker notes with an agent. Use when creating,
  editing, or reviewing a deck or talk. Trigger on 'slides' or 'deck'.
---

# Build slide decks

Goal: slides the speaker can present with no cleanup. A deck-specific `AGENTS.md` carries the decisions, so the agent does not guess. These rules come from Brandon Amos's presentation `AGENTS.md` (CC-BY-4.0). Read the full original in [references/bamos-agents.md](references/bamos-agents.md) as an example of a per-deck file.

## Tool choice

- Use a plain-text source, such as markdown or LaTeX. Keep slides and speaker notes in one source file.
- Do not lock the deck to one model's artifact format.
- Fork or reuse existing slide software. Do not write a slide engine from scratch.
- Option: `colloquium` (`uv tool install colloquium`). Its README lists markdown slides, single-file HTML output, and `colloquium capture` for per-slide PNGs.

## Start a deck

If the deck folder has an `AGENTS.md`, read it first. It overrides this skill.

If it has none, create one before you edit slides. Fill it from the user's answers and the existing slides:

1. Scope: the source file, the slide order, and the speaking voice.
2. Style: background, font, title size, a palette with one fixed meaning per color, and detail text.
3. Evidence: where sources live, how to cite, and which numbers are estimates.
4. Build: the commands that build, check, and preview.
5. Git: what to stage. Do not commit or push unless asked.

## Edit rules

- Make the exact edit requested. Apply a decided format to all similar slides. Keep unrelated work and the author's voice.
- Keep each slide with its speaker notes. Use stable labels.
- Keep the build self-contained. Put generated files in ignored directories. Do not restore unused slides or old assets in a polish pass.
- After a cut or reformat, audit what you removed. Do not drop a qualification, result, or distinction.

## Style rules

- Use a minimal style: plain background, one text font, large left-aligned titles, gray secondary text, few accents.
- Do not add title bars, decorative subtitles, or summary slogans.
- Give each role one color across all related diagrams. Keep box labels dark. Use accents for fills and borders.
- Keep ordinary titles on one line. If text crowds, change the layout or cut words. Do not shrink one element.
- Keep titles, body text, and peer labels at one size and baseline. Skip the final period on one-line statements.
- Prefer figures and compact tables to prose. Put long explanations, assumptions, and limits in speaker notes. Keep any fact needed to read a visual on the slide.

## Diagram and table rules

- Keep spacing inside a group smaller than spacing between groups. Align peer headings, equations, captions, and table rows.
- Leave clear space around text, arrows, and citations.
- Separate real groups with thin rules. Avoid heading banners and needless boxes.
- Keep geometry the same across build steps. Overlay changes on an unchanged base. Fade inactive parts.
- Use straight arrows for simple flow. Prefer a vertical process to a wrapping flowchart. Trace each connector from its true source to its true target.
- Give callouts, circles, and connectors one accent color and one stroke width.
- Use aligned table columns and equal row padding. Keep tab or progress marks at a fixed position across a sequence.

## Evidence rules

- Cite a source for each factual claim in slides and notes. Keep URLs and locators in a sources file or in notes.
- Mark estimates and illustrative diagrams. Never present them as measured results.
- Use one wording for each repeated number or term, in slides and notes.
- State assumptions, such as rates and sizes, once in the notes, with units.

## Build and review

Run one final check when the edits are done:

1. Run the project's check command.
2. Render the full deck. For a polish request, also review the argument flow, math, attribution, dates, and units.
3. Inspect each changed slide at slide size. Zoom into dense diagrams and tables. Check text bounds, undefined references, clipped images, label collisions, and notes coverage.

A successful compile is not visual verification.

## Gotchas

- The original file holds facts from one talk (palette, slide names, numbers). Do not copy them into another deck.
- Put talk facts in the deck's own `AGENTS.md`, not in this skill.
