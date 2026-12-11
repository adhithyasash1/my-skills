---
name: zx-scripts
description: >-
  Writes shell-heavy JavaScript or TypeScript scripts with zx. Use when asked for
  a Node script that runs commands or moves files. Trigger on 'zx'.
---

# Write scripts with zx

Use `zx` for scripts that mostly run shell commands. Use plain Node for code with little shell work.

## Start a script

1. Create `script.mjs` with the shebang `#!/usr/bin/env zx`.
2. Call commands with the `$` template: `await $\`git status\``.
3. Run it with `zx script.mjs`.

The global `zx` is installed with npm (`zx@8.8.5`, the latest release on npm). The repo `main` branch lists 8.9.0, which is not published.

## Rules

- Pass values with `${value}` inside `$`. zx escapes each argument. Do not build shell strings with `+` or template text.
- Check exit codes. A failed `$` command throws by default, so let the error stop the script.
- Keep one script to one task. Move reusable logic into a function, not a second script.
- Pin the zx version in the project `package.json` for team scripts.

## Gotchas

- Use `.mjs` or `.ts` with ESM `await`. A `.js` file needs `"type": "module"` in its package.json.
- Use `zx` in CI only after a pinned install. A global install drifts between machines.
