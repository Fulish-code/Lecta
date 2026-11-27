# Lecta packs

Install with `claude plugin install <pack>@lecta --scope project`.

| Pack | Skills | When it fits |
|---|---|---|
| `essentials` | `verification-before-completion`, `systematic-debugging`, `handoff` (only with `/essentials:handoff`) | Any project with code |
| `git-guard` | Hook: blocks force push, `reset --hard`, `clean -f`, `branch -D`, `checkout .`, deleting tags or stashes, history rewrites. Allows a normal push. Needs Python 3 | Any git repository |
| `tdd` | `test-driven-development` | Projects with automated tests (or that should have them) |
| `obsidian` | `obsidian-markdown` | Projects with an Obsidian vault or Obsidian notes |
| `ponytail` | `ponytail` (lite/full/ultra), `ponytail-review`, `ponytail-audit`, `ponytail-debt` | Projects with code; `ponytail-audit` when inheriting a repo |
| `tool-research` | `tool-finder` | Whenever a dependency or tool has to be chosen |

## Profiles

- **Base:** `essentials` + `git-guard`.
- **With tests:** + `tdd`.
- **With notes in Obsidian:** + `obsidian`.
- **Choosing a stack or many dependencies:** + `tool-research`.
- **Lean code / inherited repo:** + `ponytail`.

## Overlaps and precedence

- `tdd` + `ponytail`: TDD wins (the failing test first). Ponytail only asks for "a small test", which could come
  later. Write this in the project notes.
- `ponytail-review` overlaps with Claude Code's built-in `/code-review`; use one, not both.
- `systematic-debugging` already covers what other debugging skills do; do not add a second one.
- `tool-finder` and `ponytail` agree: both check the stdlib and installed dependencies before adding a new one.

## Built into Claude Code (no skill needed)

`/code-review`, `/simplify`, `/security-review`.
