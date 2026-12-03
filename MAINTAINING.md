# Maintaining Lecta

**English** · [Español](MANTENIMIENTO.md)

## Reviewing a candidate

1. Read the whole `SKILL.md`, every file in `references/`, every script and every hook. Check `allowed-tools`.
2. Check the repository: license (it must allow redistribution), stars, last activity, archived or not.
3. Reject it if it imposes a git workflow, sends code or prompts to third parties without asking, or ships a hook
   that changes behaviour beyond what it says.
4. If it passes, copy it into the right pack under `plugins/<pack>/skills/`, with only generic changes (nothing
   specific to one project), and copy its license as `LICENSE.txt` inside the skill folder, as `plugins/<pack>/LICENSE-<origin>.txt` and into `licenses/`.
5. Update both catalogs (`CATALOG.md`, `CATALOGO.md`), the pack table in `plugins/lecta/skills/setup/SKILL.md` if the
   packs change, and add an entry in `reviews/`.
6. Run `claude plugin validate .` before committing.

## Weekly check

1. **Published skills:** for each origin, look at the changes since the last review
   (`gh api repos/<repo>/commits?since=<date>&path=<skill path>`). If a skill changed, read the diff; if it
   improves things and fits the criteria, update the copy here.
2. **Candidates:** check that they are still alive (stars, last activity, archived). Mark abandoned ones ⛔.
3. **News and replacements:** search (skills.sh, r/ClaudeCode, Hacker News, Anthropic, Trail of Bits, Vercel,
   Microsoft) for new skills that improve or replace something here. Add them as 🟡 with the reason.
4. **Sustained hype:** look for what was hyped a few weeks ago (GitHub Trending, skill lists, r/ClaudeCode,
   Hacker News, blogs) and check on GitHub that it is still alive: stars, a recent push, not archived. What holds
   up goes in as 🟡 under "Sustained hype", marked as untested, with what kind of project it suits and its
   warnings (hooks, license, external services). A one-day spike is not enough: it has to keep growing or stay
   active weeks later; distrust brand-new repos that copy a famous name.
5. **Claude Code:** check whether new built-in features (skills, hooks, commands) make a Lecta skill obsolete,
   as happened with `/code-review`, `/simplify` and `/security-review`.
6. Write the result in `reviews/YYYY-MM-DD.md`.
