---
name: setup
description: Lecta setup assistant. Looks at the current project, asks the user's preferences (only the first time), and proposes which Lecta packs or skills to install, then installs only what the user approves. Use when the user runs /lecta:setup, starts a new project and asks which skills or plugins to use, or asks to review the Lecta skills installed in a project.
argument-hint: "[review] (optional: re-check what is installed)"
---

# Lecta setup

Lecta is a curated catalog of Claude Code skills grouped in small packs. Your job: pick the few that fit this
project (4 to 8 skills at most; more bloat the context and trigger worse), explain why, and install only what the
user approves. Speak the user's language.

## 1. Preferences (only once)

Read `~/.claude/lecta-preferences.md` with the Read tool, not a shell command (it is outside the project, so Claude Code may ask the user for permission
once; say so in one line before reading). If it exists, use it and do not ask again (mention in one line that you
used it, and that the user can edit it). If it does not exist, first take what the user's instructions already
answer (for example the global `CLAUDE.md`: language, git rules) and say where each answer came from; ask only the
rest, in a single round (AskUserQuestion when available), then save all the answers there:

- Language for replies and handoff notes.
- Git workflow the skills must respect: direct commits on the main branch, or branches and pull requests. Lecta
  never installs anything that imposes a git workflow, but the answer goes into the project notes.
- Install mode by default:
  - **plugin** (recommended): `claude plugin install <pack>@lecta --scope project`. Updates come with the
    marketplace; the skill files cannot be edited per project.
  - **copy**: skill folders copied into `<project>/.claude/skills/`. Editable per project; no automatic updates.
- Whether third-party services may be used (for example documentation APIs). Default: no, ask each time.

The file is plain Markdown with one line per answer. Never store keys, emails or other personal data in it.

## 2. Look at the project

Without running the project, find out:
- Languages and build files (`package.json`, `pyproject.toml`, `Cargo.toml`, `go.mod`, `*.asd`, ...).
- Test command, if there is one (scripts, CI config, test folders).
- Whether there is an Obsidian vault (a `.obsidian/` folder or many `[[wikilinks]]`).
- Whether it is a git repository.
- What is already installed: `<project>/.claude/skills/`, `<project>/.claude/settings.json`, and
  `claude plugin list`.

## 3. Propose

Install with `claude plugin install <pack>@lecta --scope project`.

| Pack | Skills | When it fits |
|---|---|---|
| `essentials` | `verification-before-completion`, `systematic-debugging`, `receiving-code-review`, `handoff` (only with `/essentials:handoff`) | Any project with code |
| `git-guard` | Hook: blocks force push, `reset --hard`, `clean -f`, `branch -D`, `checkout .`, deleting tags or stashes, history rewrites. Allows a normal push. Needs Python 3 | Any git repository |
| `tdd` | `test-driven-development` | Projects with automated tests (or that should have them) |
| `obsidian` | `obsidian-markdown`, `obsidian-bases`, `json-canvas` | Projects with an Obsidian vault or Obsidian notes. In copy mode, `obsidian-bases` only if the vault has `.base` files or the user wants database views, `json-canvas` only for `.canvas` files or diagrams |
| `ponytail` | `ponytail` (lite/full/ultra), `ponytail-debt` | Projects with code where lean changes matter. `ponytail-debt` pays off when the code uses `shortcut:` comments (search for them) |
| `ponytail-reports` | `ponytail-review`, `ponytail-audit` (one-shot reports) | `ponytail-audit` when inheriting a repo or before a big cleanup. Skip `ponytail-review` if the user already uses `/code-review` |
| `planning` | `writing-plans`, `doubt-driven-development` (only with `/planning:doubt-driven-development`) | Projects with multi-step changes worth planning first; doubt-driven for risky decisions (migrations, auth, concurrency, irreversible steps) |
| `grill` | `grilling`, `grill-me` and `grill-with-docs` (both only with `/`), `domain-modeling` | When designs are discussed before coding; `grill-with-docs` / `domain-modeling` when the project keeps (or should keep) a `GLOSSARY.md` and ADRs. Skip `domain-modeling` if the project already has its own decision log |
| `tool-research` | `tool-finder` | Whenever a dependency or tool has to be chosen |

Profiles: **base** `essentials` + `git-guard`; **with tests** + `tdd`; **with Obsidian notes** + `obsidian`;
**choosing a stack or many dependencies** + `tool-research`; **lean code** + `ponytail`; **inherited repo** + `ponytail-reports`; **big or risky changes** + `planning`;
**design discussions, domain language** + `grill`.

Overlaps and precedence:
- `tdd` + `ponytail`: TDD wins (the failing test first). Ponytail only asks for "a small test", which could come
  later. Write this in the project notes.
- `ponytail-review` overlaps with Claude Code's built-in `/code-review`; use one, not both.
- Do not add a second debugging skill next to `systematic-debugging`.
- `writing-plans` already writes test-first steps; with `tdd` installed they agree. Plans follow the project's commit
  rules, never the example in the skill.
- Skills that only run with `/` (`handoff`, `grill-me`, `grill-with-docs`, `doubt-driven-development`) cost almost
  nothing until used; they barely count against the 4-8 limit.
- Built into Claude Code, no skill needed: `/code-review`, `/simplify`, `/security-review`.
- In copy mode a pack can be partial: copy only the skills that fit (for example only `ponytail`, without `ponytail-debt`).

Propose a short list with one line of reason per pack, and say what you left out and why. Candidates that are not yet reviewed are
in the catalog (`CATALOG.md` in https://github.com/Fulish-code/Lecta); mention one only when the project clearly
needs it, and say it is unreviewed.

Ask for approval before installing anything.

## 4. Install what was approved

**Plugin mode**
1. If `claude plugin marketplace list` does not show `lecta`, run
   `claude plugin marketplace add Fulish-code/Lecta`.
2. For each approved pack: `claude plugin install <pack>@lecta --scope project`.
3. Tell the user to restart Claude Code (or run `/reload-plugins`) so the skills load.

**Copy mode**

Claude Code protects `<project>/.claude/`, so every write there asks the user. Keep it to two approvals: one shell
command that copies everything, and one edit of `settings.json` if `git-guard` was chosen. Say so before starting.
Never write the skill files one by one with the Write tool.

1. Find Lecta on disk: read `~/.claude/plugins/known_marketplaces.json` with the Read tool and take
   `lecta.installLocation` (`<src>`). It is the full marketplace, already downloaded. If `lecta` is not there, run
   `claude plugin marketplace add Fulish-code/Lecta` and read it again. Do not clone the repository.
2. In a single shell command, create `<project>/.claude/skills/` and copy each approved skill folder from
   `<src>/plugins/<pack>/skills/<skill>` into it. Each skill folder already carries its `LICENSE.txt`; copy nothing
   else. For `git-guard`, the same command copies `block_dangerous_git.py` and `LICENSE-block_dangerous_git.txt`
   from `<src>/plugins/git-guard/hooks/` to `<project>/.claude/hooks/`. For example, in PowerShell:
   ```powershell
   $s='<src>\plugins'; New-Item -ItemType Directory -Force .claude\skills,.claude\hooks | Out-Null
   Copy-Item -Recurse -Force "$s\essentials\skills\verification-before-completion","$s\tdd\skills\test-driven-development" .claude\skills\
   Copy-Item -Force "$s\git-guard\hooks\block_dangerous_git.py","$s\git-guard\hooks\LICENSE-block_dangerous_git.txt" .claude\hooks\
   ```
   or in Bash:
   ```bash
   s='<src>/plugins'; mkdir -p .claude/skills .claude/hooks
   cp -r "$s/essentials/skills/verification-before-completion" "$s/tdd/skills/test-driven-development" .claude/skills/
   cp "$s/git-guard/hooks/block_dangerous_git.py" "$s/git-guard/hooks/LICENSE-block_dangerous_git.txt" .claude/hooks/
   ```
3. For `git-guard`, merge this into `<project>/.claude/settings.json` in one edit (keep the hooks already there):
   ```json
   { "hooks": { "PreToolUse": [ { "matcher": "Bash|PowerShell", "hooks": [ { "type": "command",
     "command": "python3 -I \"$CLAUDE_PROJECT_DIR/.claude/hooks/block_dangerous_git.py\"" } ] } ] } }
   ```
   If `python3` is not on the PATH (common on Windows), use `python` instead.
4. If a step is refused, do not retry it another way: tell the user which approval is missing, or offer plugin
   mode, which needs no file copies.

## 5. Project notes

Add or update a `## Lecta` section in the project's `CLAUDE.md` (create the file if needed), short:
- Installed packs and the date (YYYY-MM-DD).
- The commands the skills need: how to run the tests, how to build.
- Precedence when skills overlap (see section 3), for example: with `tdd` installed, the failing test comes first
  even when `ponytail` only asks for "a small test".
- The git workflow from the preferences.

Ask before committing the `.claude/` folder or `CLAUDE.md`: some users keep them out of git.

## `review` argument

Compare what is installed with the table in section 3 and the online catalog: report skills that no longer fit,
overlaps, and updates (`claude plugin update <pack>@lecta`). Change nothing without approval.

## Rules

- Never install, update or remove anything without the user's approval.
- Never send the user's code or prompts to a third-party service without asking.
- Install per project, not globally, unless the user decides otherwise.
