---
name: mermaid-render
description: >-
  Renders Mermaid diagrams to PNG or SVG with mmdr. Use when previewing Mermaid,
  or before pasting it into a PR. Trigger on 'mermaid' or 'mmdr'.
---

# Render Mermaid with mmdr

Render with `mmdr`, installed with Homebrew (`1jehuang/mmdr/mmdr`, version 0.2.2). It runs in milliseconds and needs no Chromium.

## Render a diagram

1. Save the Mermaid source to a file, such as `diagram.mmd`.
2. Run `mmdr -i diagram.mmd -o diagram.png -e png`.
3. Open the PNG with the Read tool and check the labels and arrows.

For SVG, run `mmdr -i diagram.mmd -o diagram.svg -e svg`. Pipe input with `-i -`.

## Gotchas

- `mmdr` exits 0 and writes output even for invalid syntax. Do not treat a zero exit code as proof the diagram is valid. Check the image.
- Use `--fastText` only for quick previews. It uses approximate label widths.
- Support covers 23 diagram types. Check the README before you rely on a rare type.
- This skill renders only. For a GitHub check, paste the Mermaid block into the PR preview, because GitHub renders Mermaid with its own engine.
