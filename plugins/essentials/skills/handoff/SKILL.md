---
name: handoff
description: Updates the project's handoff file (HANDOFF.md, or RETOMAR.md for Spanish-speaking users) with the session state so the next session can pick up without losing anything. Use only when the user asks to close the session, hand off, or write down where things stand.
argument-hint: "What will the next session be for? (optional)"
disable-model-invocation: true
---

# Handoff

The handoff file lives at the repository root and carries the state between sessions. It is personal working
state, not project history: it must not be committed. If it is not in `.gitignore`, add it.

Based on the `handoff` skill from mattpocock/skills (MIT). Changes: the file lives in the project (not in a temp
folder), it is updated in place instead of rewritten, and it is never committed.

## Which file

1. If `HANDOFF.md` or `RETOMAR.md` already exists, use that one.
2. Otherwise create `HANDOFF.md`, or `RETOMAR.md` if the user writes in Spanish. Write it in the user's language.

## Steps

1. Read the whole file before touching it.
2. Update it, keeping whatever is still true:
   - **Where we are**: absolute date (YYYY-MM-DD) and the verified state (tests passing, what is uncommitted
     according to `git status`).
   - **Done**: what was finished this session, one line each.
   - **Next session, in order**: concrete tasks with files and commands.
   - **Running jobs**: name, since when, log location and how to resume it if it stops.
   - **Open issues**: remove the solved ones, add the new ones.
3. Do not duplicate what already lives elsewhere (design docs, notes, commits): link to it by path.
4. If the project keeps a log of problems or decisions (for example a notes vault), create or update the note for
   the problem that appeared or was solved.
5. If useful, name the skills worth using next session (for example `systematic-debugging` if a bug is still open).
6. Never write keys, passwords or personal data.

If the user passed arguments, they are the goal of the next session: order the tasks around it.
