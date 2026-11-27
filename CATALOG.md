# Lecta catalog

**English** · [Español](CATALOGO.md)

Status: ✅ reviewed and published in Lecta · 🟡 candidate (the repository exists, not fully reviewed) · ⛔ rejected.

Stars, licenses and activity checked on GitHub on 2026-11-26/27. "Reviewed" means the whole `SKILL.md`, every
reference, every script and every hook were read, and it does nothing it does not say.

## Criteria

- Single skills over complete third-party plugins: plugins can bring hooks (for example at session start) that
  change behaviour across the whole project.
- Nothing that imposes a git workflow (branches, pull requests, commit format): that is each user's call.
- Nothing that sends code or prompts to third-party services without asking first.
- Few skills per project (4 to 8): too many bloat the context and trigger worse.

---

## ✅ In Lecta

| Pack | Skill / hook | Source | What it does | Lecta changes |
|---|---|---|---|---|
| `essentials` | `verification-before-completion` | obra/superpowers (MIT) | Nothing is called done without running the check and reading its output | None |
| `essentials` | `systematic-debugging` | obra/superpowers | Root cause before fixing, in 4 phases; after 3 failed fixes, question the design | Removed an npm script and a TypeScript example |
| `essentials` | `handoff` | based on `handoff` from mattpocock/skills (MIT) | Updates `HANDOFF.md` (or `RETOMAR.md`) when closing a session; on request only | The file lives in the project, is updated instead of rewritten, and is never committed |
| `git-guard` | hook `block_dangerous_git.py` | based on git-guardrails from mattpocock/skills | Blocks force push, `reset --hard`, `clean -f`, `branch -D`, `checkout .`, deleting tags or stashes, history rewrites. **Allows a normal push** | Rewritten in Python without `jq`; ignores quoted text; works for Bash and PowerShell |
| `tdd` | `test-driven-development` | obra/superpowers | The failing test first; guidance to keep tests honest | Removed references to superpowers |
| `obsidian` | `obsidian-markdown` | obsidianmd/obsidian-skills (official, MIT) | Obsidian syntax: wikilinks, callouts, properties, embeds | None |
| `ponytail` | `ponytail`, `ponytail-review`, `ponytail-audit`, `ponytail-debt` | DietrichGebert/ponytail (MIT, commit `ebd8654`) | The smallest complete change: reuse the project, the stdlib or an installed dependency; levels lite/full/ultra. Change review, repo audit and a ledger of `shortcut:` comments | Skills only, without the plugin or its Node hooks. Reports in the user's language. Dropped `-gain` (the author's benchmark figures) and `-help` |
| `tool-research` | `tool-finder` | PaulRBerg/agent-skills (MIT, commit `bacb99d`) | Finds, compares and recommends libraries, CLIs, extensions, databases or skills from primary sources; first checks whether the stdlib or something installed is enough | Removed the author's `coordination: exempt` header and `agents/openai.yaml`; added `winget`/`scoop` for Windows and answering in the user's language |
| `lecta` | `setup` | own | Looks at the project, asks preferences once and proposes what to install | — |

Precedence between skills: see [packs.md](plugins/lecta/skills/setup/references/packs.md).

---

## 🟡 Candidates by area

### Tool research
| Skill | Repo | For | Note |
|---|---|---|---|
| `tech-selection-research` | aAAaqwq/AGI-Super-Team (MIT, 121★) | Technology selection: Quick Scan, Shortlist, Decision Pack (with ADR and PoC plan), Trend Update; source hierarchy and `Verified`/`Inference`/`Needs PoC` labels | Matrix script reviewed (local only, no network). Runs only via `/`. ⚠ The Decision Pack uses 40-60% of the context |
| `supply-chain-risk-auditor` | trailofbits/skills (CC-BY-SA, 8.5k★) | Risk of the dependencies already in use (npm, PyPI, Go): advisories, abandoned repos, single publisher, install scripts | Needs `uv` and an authenticated `gh`. Never installs or runs the project |
| `context7-mcp` / `context7-cli` | upstash/context7 (MIT, 65k★) | Current, version-specific docs for a library | ⚠ Sends queries to Upstash's servers |
| `research` | dwmkerr/claude-toolkit (MIT, 24★) | Generic technical research with 2-3 sources per option | `tool-finder` does the same, better |

| | `tool-finder` ✅ | `tech-selection-research` | `supply-chain-risk-auditor` | `context7` |
|---|---|---|---|---|
| Answers | What do I use? | Do we adopt this technology? | Are my current deps safe? | How do I use version X? |
| Context cost | Low | High | Medium | Low |
| External services | Searches only | Searches only | Registries and GitHub | **Upstash** |

### Planning and design
| Skill | Repo | For | Note |
|---|---|---|---|
| `writing-plans` | obra/superpowers | Turns a design into micro-tasks with exact files and commands | Text only; strong candidate |
| `grill-with-docs` / `grill-me` | mattpocock/skills | Interviews you about the design and keeps a glossary and ADRs | |
| `doubt-driven-development` | addyosmani/agent-skills | Adversarial reviewer before risky decisions | |
| `spec-driven-development` | addyosmani/agent-skills | Living requirements in git and ordered tasks | |
| `brainstorming` | obra/superpowers | Questions and design before coding | ⚠ brings its own web server (Node) |

### Testing and review
| Skill | Repo | For | Note |
|---|---|---|---|
| `requesting-code-review` / `receiving-code-review` | obra/superpowers | Review by a clean subagent; handling feedback without blind obedience | Claude Code has `/code-review` |
| `mutation-testing` | trailofbits/skills (CC-BY-SA) | Checks whether the tests would catch real bugs | |
| `webapp-testing` | anthropics/skills | Web testing with Playwright | Web only |
| `playwright-cli` | microsoft/playwright-cli | Browser from the terminal | Web only |

### Quality and architecture
| Skill | Repo | Note |
|---|---|---|
| `improve-codebase-architecture` | mattpocock/skills | Finds friction and proposes refactors |
| `code-simplification` | addyosmani/agent-skills | Claude Code has `/simplify` |
| `clean-architecture` · `kent-beck-style` | nathankim0/clean-architecture-skills | Small repo |

### Git and releases
| Skill | Repo | For |
|---|---|---|
| `changelog-generator` | ComposioHQ/awesome-claude-skills | Release notes from commits |
| `open-sourcing` | trailofbits/skills | Audit secrets and license before making a repo public |

### Docs and Obsidian
| Skill | Repo | Note |
|---|---|---|
| `obsidian-bases` · `json-canvas` · `defuddle` · `obsidian-cli` | obsidianmd/obsidian-skills (official) | Trusted source; not read yet |
| `documentation-engineer` (subagent) | rohitg00/awesome-claude-code-toolkit | Checks docs against the real code |
| `claude-obsidian` | AgriciDaniel/claude-obsidian | "Second brain" for a personal vault |

### Security
| Skill | Repo |
|---|---|
| `static-analysis` · `semgrep-rule-creator` · `insecure-defaults` · `differential-review` | trailofbits/skills |
| `owasp-security` | agamm/claude-code-owasp |

Claude Code has `/security-review`.

### Web and design
| Skill | Repo |
|---|---|
| `frontend-design` · `canvas-design` | anthropics/skills |
| `react-best-practices` · `web-design-guidelines` | vercel-labs/agent-skills |
| `impeccable` | pbakaus (⚠ brings a Rust hook) |

### DevOps and databases
| Skill | Repo |
|---|---|
| `dockerfile-generator` · `github-actions-validator` | akin-ozer/cc-devops-skills |
| `supabase-postgres-best-practices` | supabase/agent-skills |

### Context and tokens
| Tool | Repo | Note |
|---|---|---|
| Graphify | Graphify-Labs/graphify | Code graph; only for large repos; installs a Python package and hooks |
| caveman | juliusbrussee | Terse replies |
| context-compression | muratcankoylan | Structured context compaction |

---

## ⛔ Rejected

| What | Why |
|---|---|
| Full `obra/superpowers` plugin | Its session-start hook pushes towards branches and worktrees. Single skills are used instead |
| `using-git-worktrees` · `finishing-a-development-branch` · `git-workflow-and-versioning` | They impose a git workflow |
| Original git-guardrails | Blocks every `git push`. Replaced by `git-guard` |
| Original `handoff` | Writes to the temp folder. Replaced by the `essentials` `handoff` |
| `subagent-driven-development` | Launches many subagents; expensive for small projects |
| `tech-research` (psylch, 2★) | Uses Grok with the browser's logged-in session and DeepWiki (third parties) and spawns agent teams |
| `tech-stack-evaluator` (alirezarezvani) | Built for companies: 5-year TCO, clouds, fixed weights |
| `translate-bridge` | Sends every prompt to an external translation API |
| `claude-code-obsidian` (az9713) · `util-research-library` · `research-guide` | No license and almost no usage |
