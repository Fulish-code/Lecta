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

Read `~/.claude/lecta-preferences.md`. If it exists, use it and do not ask again (mention in one line that you
used it, and that the user can edit it). If it does not exist, ask in a single round (AskUserQuestion when
available), then save the answers there:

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

Read [references/packs.md](references/packs.md) for the packs, their skills and when each fits. Propose a short
list with one line of reason per pack, and say what you left out and why. Candidates that are not yet reviewed are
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
1. Shallow-clone the repository into a new, empty temporary folder:
   `git clone --depth 1 https://github.com/Fulish-code/Lecta <tmp>/lecta`.
2. Copy each approved skill folder from `<tmp>/lecta/plugins/<pack>/skills/<skill>` to
   `<project>/.claude/skills/`, plus the pack's `LICENSE-*.txt` next to it.
3. For `git-guard`, copy `hooks/block_dangerous_git.py` to `<project>/.claude/hooks/` and merge this into
   `<project>/.claude/settings.json` (keep the hooks already there):
   ```json
   { "hooks": { "PreToolUse": [ { "matcher": "Bash|PowerShell", "hooks": [ { "type": "command",
     "command": "python3 -I \"$CLAUDE_PROJECT_DIR/.claude/hooks/block_dangerous_git.py\"" } ] } ] } }
   ```
   If `python3` is not on the PATH (common on Windows), use `python` instead.
4. Delete the temporary clone.

## 5. Project notes

Add or update a `## Lecta` section in the project's `CLAUDE.md` (create the file if needed), short:
- Installed packs and the date (YYYY-MM-DD).
- The commands the skills need: how to run the tests, how to build.
- Precedence when skills overlap (see packs.md), for example: with `tdd` installed, the failing test comes first
  even when `ponytail` only asks for "a small test".
- The git workflow from the preferences.

Ask before committing the `.claude/` folder or `CLAUDE.md`: some users keep them out of git.

## `review` argument

Compare what is installed with `references/packs.md` and the online catalog: report skills that no longer fit,
overlaps, and updates (`claude plugin update <pack>@lecta`). Change nothing without approval.

## Rules

- Never install, update or remove anything without the user's approval.
- Never send the user's code or prompts to a third-party service without asking.
- Install per project, not globally, unless the user decides otherwise.
