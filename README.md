# Lecta

**English** · [Español](README.es.md)

A curated, reviewed catalog of [Claude Code](https://docs.claude.com/en/docs/claude-code) skills, grouped in small
packs you install per project. *Lecta* is Latin for "chosen, picked out".

There are thousands of skills out there and most are unreviewed. Lecta keeps a few, reads every file before
publishing one, says exactly what was changed from the original, and re-checks them every week.

## Install

```
/plugin marketplace add Fulish-code/Lecta
/plugin install lecta@lecta
```

Then, in a project, run `/lecta:setup`. It looks at the project, asks your preferences once (saved in
`~/.claude/lecta-preferences.md`), proposes a few packs and installs only what you approve.

Or install packs directly, per project:

```
claude plugin install essentials@lecta --scope project
```

## Packs

| Pack | What you get |
|---|---|
| `lecta` | `/lecta:setup`: the assistant that picks packs for a project |
| `essentials` | `verification-before-completion`, `systematic-debugging`, `receiving-code-review`, `handoff` (session handoff file) |
| `git-guard` | Hook that blocks destructive git commands (force push, `reset --hard`, `clean -f`, `branch -D`...) and allows a normal push. Needs Python 3 |
| `tdd` | `test-driven-development` |
| `obsidian` | `obsidian-markdown`, `obsidian-bases`, `json-canvas` |
| `ponytail` | `ponytail`, `ponytail-debt`: the smallest complete change, and a ledger of the shortcuts taken |
| `ponytail-reports` | `ponytail-review`, `ponytail-audit`: one-shot review of a change or audit of a whole repo |
| `planning` | `writing-plans`: exact, test-first implementation plans · `doubt-driven-development`: adversarial review of risky decisions |
| `grill` | `grill-me`, `grill-with-docs`, `grilling`, `domain-modeling`: design interviews, glossary and ADRs |
| `tool-research` | `tool-finder`: choose libraries and tools from primary sources |

Suggested start: `essentials` + `git-guard`, then `tdd` if the project has tests.

The full list, with candidates and rejected skills and the reasons, is in the [catalog](CATALOG.md).

## Principles

- **Reviewed:** every published file was read. No hidden network calls, no hooks you did not ask for.
- **Neutral about git:** nothing imposes branches, pull requests or a commit format.
- **No third parties without asking:** nothing sends your code or prompts to an outside service on its own.
- **Few skills per project:** 4 to 8. More bloat the context.
- **Credited:** each skill keeps its original license and says where it comes from ([licenses/](licenses/)).

## git-guard on Windows

The hook runs `python3`. If only `python` is on your PATH, install in copy mode with `/lecta:setup` (it uses
`python`), or create a `python3` alias.

## Maintenance

How skills are reviewed and how the weekly check works: [MAINTAINING.md](MAINTAINING.md). Review log:
[reviews/](reviews/). Suggestions are welcome as issues.

## License

Lecta's own files: MIT ([LICENSE](LICENSE)). Third-party skills keep their own licenses, all MIT; see
[licenses/](licenses/) and the `LICENSE-*.txt` file in each pack.

---

Built with the help of Claude (Anthropic).
