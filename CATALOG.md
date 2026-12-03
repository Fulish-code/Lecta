# Lecta catalog

**English** · [Español](CATALOGO.md)

Status: ✅ reviewed and published in Lecta · 🟡 candidate (the repository exists, not fully reviewed) · ⛔ rejected.

Stars, licenses and activity checked on GitHub on 2026-12-03. "Reviewed" means the whole `SKILL.md`, every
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
| `ponytail` · `ponytail-reports` | `ponytail`, `ponytail-debt` · `ponytail-review`, `ponytail-audit` | DietrichGebert/ponytail (MIT, commit `ebd8654`) | The smallest complete change: reuse the project, the stdlib or an installed dependency; levels lite/full/ultra. Change review, repo audit and a ledger of `shortcut:` comments | Skills only, without the plugin or its Node hooks. Reports in the user's language. Dropped `-gain` (the author's benchmark figures) and `-help`. Split in two packs so the reports do not count against the skill limit |
| `tool-research` | `tool-finder` | PaulRBerg/agent-skills (MIT, commit `bacb99d`) | Finds, compares and recommends libraries, CLIs, extensions, databases or skills from primary sources; first checks whether the stdlib or something installed is enough | Removed the author's `coordination: exempt` header and `agents/openai.yaml`; added `winget`/`scoop` for Windows and answering in the user's language |
| `essentials` | `receiving-code-review` | obra/superpowers (commit `22f0b46`) | Check each review comment against the code before applying it; push back with reasons, no blind obedience or flattery | Removed a reference to superpowers' own instruction file |
| `obsidian` | `obsidian-bases`, `json-canvas` | obsidianmd/obsidian-skills (official, commit `9c9560a`) | `.base` views (tables, cards, filters, formulas) and `.canvas` maps (nodes, edges, groups) | None |
| `planning` | `writing-plans` | obra/superpowers (commit `22f0b46`) | Turns a spec into small tasks with exact files, signatures, tests and commands, with a self-review | No worktrees or other superpowers skills required; plans in `docs/plans/`; commits follow the project's rules; both execution modes described inline |
| `planning` | `doubt-driven-development` | addyosmani/agent-skills (MIT, commit `e997ac5`) | Fresh-context adversarial review of risky decisions: CLAIM → EXTRACT → DOUBT → RECONCILE → STOP, at most 3 cycles | Only via `/` (each cycle spawns a subagent); no dependency on the author's personas or orchestration reference; the cross-model second opinion is offered once and only runs with an explicit yes, since it sends code to third parties |
| `grill` | `grilling`, `grill-me`, `grill-with-docs`, `domain-modeling` | mattpocock/skills (MIT, commit `6f7f783`; `domain-modeling` at `8755a4c`) | Design interview in rounds with a recommended answer per question; `domain-modeling` keeps a `GLOSSARY.md` and minimal ADRs | None, except skill names inside the plugin |
| `lecta` | `setup` | own | Looks at the project, asks preferences once and proposes what to install | — |

Precedence between skills: see [setup/SKILL.md](plugins/lecta/skills/setup/SKILL.md) (section 3).

---

## 🟡 Candidates by area

### Tool research
| Skill | Repo | For | Note |
|---|---|---|---|
| `tech-selection-research` | aAAaqwq/AGI-Super-Team (MIT, 121★) | Technology selection: Quick Scan, Shortlist, Decision Pack (with ADR and PoC plan), Trend Update; source hierarchy and `Verified`/`Inference`/`Needs PoC` labels | Matrix script reviewed (local only, no network). Runs only via `/`. ⚠ The Decision Pack uses 40-60% of the context |
| `supply-chain-risk-auditor` | trailofbits/skills (CC-BY-SA, 8.5k★) | Risk of the dependencies already in use (npm, PyPI, Go): advisories, abandoned repos, single publisher, install scripts | Needs `uv` and an authenticated `gh`. Never installs or runs the project |
| `context7-mcp` / `context7-cli` | upstash/context7 (MIT, 65k★) | Current, version-specific docs for a library | ⚠ Sends queries to Upstash's servers |
| `research` | dwmkerr/claude-toolkit (MIT, 24★) | Generic technical research with 2-3 sources per option | `tool-finder` does the same, better; `ark-research` (mckinsey/agents-at-scale-ark) is a near-identical copy |

| | `tool-finder` ✅ | `tech-selection-research` | `supply-chain-risk-auditor` | `context7` |
|---|---|---|---|---|
| Answers | What do I use? | Do we adopt this technology? | Are my current deps safe? | How do I use version X? |
| Context cost | Low | High | Medium | Low |
| External services | Searches only | Searches only | Registries and GitHub | **Upstash** |

### Planning and design
| Skill | Repo | For | Note |
|---|---|---|---|
| `spec-driven-development` | addyosmani/agent-skills | Living requirements in git and ordered tasks | Better for projects with a spec |
| `brainstorming` | obra/superpowers | Questions and design before coding | ⚠ brings its own web server (Node scripts): review it or keep only `SKILL.md` |

### Testing and review
| Skill | Repo | For | Note |
|---|---|---|---|
| `requesting-code-review` | obra/superpowers | Review by a clean subagent | Claude Code has `/code-review`; `receiving-code-review` is already in `essentials` |
| `diagnosing-bugs` | mattpocock/skills | Guided debugging | Overlaps with `systematic-debugging` |
| `code-review` | mattpocock/skills (942k installs) | Reviews the diff with two subagents: standards and spec fidelity | Overlaps with Claude Code's `/code-review` |
| `code-review-and-quality` | addyosmani/agent-skills | Pre-merge review on 5 axes with Google-style severities | Overlaps with `/code-review` |
| `review-walkthrough` | trailofbits/skills (CC-BY-SA) | HTML walkthrough of a branch's changes for human reading | Useful for large AI-made changes |
| `browser-testing-with-devtools` | addyosmani/agent-skills | DOM, console, network and Core Web Vitals via Chrome DevTools MCP | Web only; brings MCP |
| `mutation-testing` | trailofbits/skills (8k★, CC-BY-SA) | Checks whether the tests would catch real bugs | |
| `webapp-testing` | anthropics/skills | Web testing with Playwright | Web projects only |
| `playwright-cli` · `playwright-best-practices` · `playwright-skill` | microsoft/playwright-cli (15k★) · currents-dev (443★) · lackeyjb (3k★) | Browser from the terminal / best practices / screenshots | Web only |

### Quality and architecture
| Skill | Repo | For | Note |
|---|---|---|---|
| `improve-codebase-architecture` | mattpocock/skills | Finds architectural friction and proposes refactors in an HTML report | ⚠ Depends on 3 other skills (`codebase-design`, `domain-modeling`, `grilling`) and the report loads Tailwind and Mermaid from a CDN. Reviewed 2026-11-27: needs adapting |
| `code-simplification` | addyosmani/agent-skills | Simplify without changing behaviour | Claude Code has `/simplify` |
| `clean-architecture` · `kent-beck-style` | nathankim0/clean-architecture-skills (119★) | Dependency direction, simple design | |
| `ub-quality` | robert-hoffmann/uncle-bob (37★) | Uncle Bob style quality (Clean Code), limited to the code touched | Small repo |
| `clean-code` | absolutelyskilled | Clean Code, SOLID and TDD in one light `SKILL.md` | Light alternative to the Uncle Bob ones; repo not checked yet |
| `clean-general` · `clean-names` · `clean-tests` · `boy-scout` | ertugrul-dmr | Numbered Clean Code rules (G5–G36, N1–N7, T1–T9) | Python and TypeScript only |

### Git and releases
| Skill | Repo | For | Note |
|---|---|---|---|
| `changelog-generator` | ComposioHQ/awesome-claude-skills (80k★) | Release notes from commits | Useful when releases use `vX.Y.Z` tags |
| `open-sourcing` | trailofbits/skills | Audit secrets, license, etc. before making a repo public | For when a project goes public |

### Docs and Obsidian
| Skill | Repo | For | Note |
|---|---|---|---|
| `defuddle` · `obsidian-cli` | obsidianmd/obsidian-skills (official) | Clean web pages to Markdown, control Obsidian | Need external tools (defuddle CLI, Obsidian CLI); not read yet |
| `developer-docs-framework` | anivar/developer-docs-framework (19★, no declared license) | Diátaxis + style guides, templates and checklist | Small, new repo |
| `documentation-engineer` (subagent) | rohitg00/awesome-claude-code-toolkit (2.8k★) | Checks docs against the real code | No activity since 2026-05 |
| `docs-create-local` · `obsidian-master-skill` | julianobarbosa/claude-code-skills (17★) | Save external docs locally / single Obsidian skill | Small repo |
| `claude-obsidian` | AgriciDaniel/claude-obsidian (16k★) | "Second brain" that ingests sources into the vault | For a personal vault, not for code projects |

About the Diátaxis layout (`docs/tutorials`, `how-to`, `reference`, `explanation`, `adr/`): good for new projects
with docs for other people. If a project already keeps its own decision log, do not restructure it: it already
fulfils the ADR idea.

### Security
| Skill | Repo | For |
|---|---|---|
| `static-analysis` · `semgrep-rule-creator` · `insecure-defaults` · `differential-review` · `audit-context-building` · `yara-authoring` | trailofbits/skills | SAST audits with CodeQL/Semgrep, custom rules, change review |
| `owasp-security` | agamm/claude-code-owasp (463★) | OWASP Top 10:2025, ASVS, LLM |
| `snyk-fix` | snyk/studio-recipes (72★) | Fix vulnerabilities with Snyk (needs an account) |
| `awesome-skills-security` | Eyadkelleh (415★, no license) | Pentest payloads and agents; authorized labs only |

Claude Code has `/security-review`.

### Web, UI and design
| Skill | Repo |
|---|---|
| `frontend-design` · `canvas-design` | anthropics/skills (201k★) |
| `react-best-practices` · `web-design-guidelines` · `composition-patterns` | vercel-labs/agent-skills (35k★) |
| `ui-ux-pro-max` | nextlevelbuilder (154k★) |
| `impeccable` | pbakaus (117k★); ⚠ brings a Rust hook: review it |

### DevOps, Linux and databases
| Skill | Repo |
|---|---|
| `dockerfile-generator` · `terraform-validator` · `github-actions-validator` | akin-ozer/cc-devops-skills (345★) |
| `kubernetes-skill` | LukasNiessen (480★) |
| `sysadmin-security` · `sysadmin-diagnose` | HermeticOrmus (9★) |
| `supabase-postgres-best-practices` | supabase/agent-skills (3k★) |
| `postgresql-best-practices` | microsoft/postgres-skills (61★; brings an MCP server) |

### Context and tokens
| Tool | Repo | Note |
|---|---|---|
| Graphify | Graphify-Labs/graphify (153k★) | Code graph with Tree-sitter. Only worth it in large repos (hundreds of files); installs a Python package and hooks |
| code-review-graph | tirth8205 (32k★) | Same idea, PR-oriented; 30 MCP tools |
| GitNexus | abhigyanpatwari (48k★, unclear license) | Call graph for refactors |
| caveman | juliusbrussee (123k★) | Terse replies and output compression |
| lean-ctx | yvgude (3.9k★) | Read cache and compression (MCP) |
| context-compression | muratcankoylan (18k★) | Structured context compaction |

### Meta and productivity
| Skill | Repo | Note |
|---|---|---|
| `skill-creator` | anthropics/skills | Create and improve skills; some environments already ship it as `anthropic-skills:skill-creator` |
| `mcp-builder` | anthropics/skills | For building MCP servers |
| `docx` / `pdf` / `xlsx` / `pptx` | anthropics/skills | Office documents and PDF; some environments already ship them as `anthropic-skills:*` |
| `research` / `research-deep` | Weizhena/Deep-Research-skills (2.6k★) | General research; some environments already have `anthropic-skills:deep-research` |

### Sustained hype (untested)

Hyped weeks or months ago and still active (checked on GitHub on 2026-12-03). **Nobody has tested or fully
reviewed them**: they are ideas of what could help, depending on the project.

| What | Repo | What kind of project | Note |
|---|---|---|---|
| `taste-skill` | Leonxlnx/taste-skill (MIT, 125k★, since 2026-02) | Websites and UI: art direction, reference images and a browser check instead of generic design | A single skill; ships an `install.sh` (not needed) |
| `diagram-design` | cathrynlavery/diagram-design (MIT, 78k★, since 2026-04) | Docs with diagrams: 54 diagram types as editorial SVG instead of Mermaid | Plugin with Python scripts that build examples; check what runs |
| `i-have-adhd` | ayghri/i-have-adhd (MIT, 64k★, since 2026-05) | Any: answers that lead with what matters | ⚠ Ships "always-on" hooks injected into every session; use the skill only |
| `find-skills` | vercel-labs/skills (MIT, 42k★, 4.3M installs per skills.sh) | Finding skills for a project | Overlaps `tool-finder` and `/lecta:setup`; the `npx skills` CLI installs globally |
| `claude-seo` | AgriciDaniel/claude-seo (MIT, 34k★, since 2026-02) | Public websites: technical SEO, schema, E-E-A-T | 29 sub-skills and 20 subagents: heavy; self-promoted by its author |
| Everything Claude Code (ECC) | affaan-m/ECC (MIT, 316k★) | Full harness: skills, memory, security, research | ⚠ Huge and ships hooks: at most, take single skills |
| `claude-code-best-practice` | shanraisshan (MIT, 70k★) | Reference guide, not a skill | To read, not to install |
| Official plugin directory | anthropics/claude-plugins-official (Apache-2.0, 49k★) | Plugins reviewed by Anthropic | Source to watch at every review |
| MiroFish | 666ghj/MiroFish (AGPL-3.0, 87k★, #1 on Trending in March 2026) | Simulations and predictions with agent swarms | Not a skill but an app; AGPL (cannot go into Lecta); no push since 2026-10-16; publishes no accuracy measure |

Loading MCPs on demand: no repo with sustained hype was found. There are small projects (`Consiliency/pmcp`, 24★,
active; `sitbon/magg`, 143★; `anaisbetts/mcp-installer`, 1.5k★, idle since 2024). Claude Code 2.1.332 already lets
MCP servers ship skills (beta).

---

## ⛔ Rejected

| What | Why |
|---|---|
| Full `obra/superpowers` plugin | Its session-start hook pushes towards branches and worktrees. Single skills are used instead |
| `using-git-worktrees` · `finishing-a-development-branch` · `pr` · `git-workflow-and-versioning` | They impose a git workflow (branches, PRs or their own commit rules) |
| Original git-guardrails | Blocks every `git push`. Replaced by `git-guard` |
| Original `handoff` | Writes to the temp folder. Replaced by the `essentials` `handoff` |
| `subagent-driven-development` | Launches many subagents; expensive for small projects |
| `clean-code-skills` (hatlesswizard, 5★) · `martin-clean-code` (5★) | Uncle Bob's Clean Code, but almost no usage; the ertugrul-dmr one is Python/TS only. For that style, prefer `ub-quality` |
| `tech-research` (psylch, 2★) | Uses Grok with the browser's logged-in session and DeepWiki (third parties) and spawns agent teams |
| `tech-stack-evaluator` (alirezarezvani) | Built for companies: 5-year TCO, clouds, fixed weights |
| `util-research-library` (dawiddutoit) · `research-guide` (beshkenadze) | 2-4★ and no license |
| `claude-code-obsidian` (az9713, 4★) | Nearly abandoned and no license |
| `translate-bridge` (xiaobaaaa, 1★) | Translates every prompt with an external API (or Ollama): sends prompts to third parties. The real loss when working in Spanish is small |
| `claude-english-buddy-for-claude` (xiaolai, 36★) | Forces you to write in English |
