---
name: git-worktrees
description: >-
  Manages git worktrees and branches with one task per worktree and PR. Use when
  creating, switching, cleaning up, or removing worktrees or branches.
---

# Git worktrees

Goal: one task, one worktree, one branch, one PR. No worktree outlives its PR. No work exists only in a worktree.

## Start a session in a repo with worktrees

1. Run `git fetch --prune`, `git worktree list`, and `git branch -vv`.
2. Remove clean worktrees whose PR merged.
3. List the rest for the user.

## Create or switch

- Before you create a worktree or check out a branch, run `git worktree list`. If a worktree already holds the branch, work there. Do not create a second one.
- Create worktrees in one ignored location, named after the ticket (for example `.scratchpad/wt/<ticket>`). Never share a worktree between sessions or agents.
- Work on a named branch. If HEAD is detached, run `git switch -c <branch>` before you commit.
- Add tool-generated files (`.python-version`, `.cursor/plans/`) to `.git/info/exclude` so they do not make worktrees dirty.
- Push early. Cursor deletes old worktrees past `cursor.worktreeMaxCount` (default 25), including ones made with `git worktree add`.

## End a session

Commit, push, and confirm `git status` is clean with no merge or rebase in progress. Report the worktree path, branch, and PR link in the final reply.

## Clean up after the PR

1. Confirm the state with `gh pr view <branch> --json state -q .state`.
2. Run `git worktree remove <path>` and `git branch -d <branch>`.
3. If `git branch -d` refuses after a squash merge, use `git branch -D` only after `gh` reports `MERGED`.

## Constraints

- Remove worktrees only with `git worktree remove`. Never `rm -rf` a worktree folder. Use `git worktree prune` only for folders that are already gone.
- Never run `git worktree remove --force` or `git branch -D` on unmerged work without the user's approval. First list the uncommitted files, unpushed commits, and detached-HEAD commits that would be lost.
- Removal deletes gitignored files such as `.env`. Copy out what you need first.

## Gotchas

- If `git worktree remove` fails partway, run `git -C <path> status`. Restore deleted tracked files with `git -C <path> restore <files>` before you retry.
