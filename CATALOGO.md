# Catálogo de Lecta

[English](CATALOG.md) · **Español**

Estados: ✅ revisada y publicada en Lecta · 🟡 candidata (el repositorio existe, sin revisar a fondo) · ⛔ descartada.

Estrellas, licencias y actividad comprobadas en GitHub el 2026-11-26/27. «Revisada» quiere decir que se leyó
entero el `SKILL.md`, cada referencia, cada script y cada hook, y que no hace nada que no diga.

## Criterios

- Skills sueltas antes que plugins completos de terceros: los plugins pueden traer hooks (por ejemplo, al iniciar
  sesión) que cambian el comportamiento en todo el proyecto.
- Nada que imponga un flujo de git (ramas, pull requests, formato de commits): eso lo decide cada usuario.
- Nada que mande el código o los prompts a servicios de terceros sin preguntarlo antes.
- Pocas skills por proyecto (de 4 a 8): demasiadas inflan el contexto y se disparan peor.

---

## ✅ En Lecta

| Paquete | Skill / hook | Origen | Qué hace | Cambios de Lecta |
|---|---|---|---|---|
| `essentials` | `verification-before-completion` | obra/superpowers (MIT) | Nada se da por terminado sin ejecutar la comprobación y leer su salida | Ninguno |
| `essentials` | `systematic-debugging` | obra/superpowers | Causa raíz antes de corregir, en 4 fases; si fallan 3 arreglos, revisar el diseño | Quitados un script de npm y un ejemplo en TypeScript |
| `essentials` | `handoff` | basada en `handoff` de mattpocock/skills (MIT) | Actualiza `HANDOFF.md` (o `RETOMAR.md`) al cerrar la sesión; solo a petición | El archivo vive en el proyecto, se actualiza en vez de reescribirse y nunca se sube a git |
| `git-guard` | hook `block_dangerous_git.py` | basado en git-guardrails de mattpocock/skills | Bloquea push forzado, `reset --hard`, `clean -f`, `branch -D`, `checkout .`, borrar etiquetas o stash, reescribir historia. **Permite el push normal** | Reescrito en Python sin `jq`; ignora el texto entre comillas; vale para Bash y PowerShell |
| `tdd` | `test-driven-development` | obra/superpowers | Primero la prueba que falla; guía para que las pruebas sean honestas | Quitadas las referencias a superpowers |
| `obsidian` | `obsidian-markdown` | obsidianmd/obsidian-skills (oficial, MIT) | Sintaxis de Obsidian: wikilinks, callouts, propiedades, embeds | Ninguno |
| `ponytail` | `ponytail`, `ponytail-review`, `ponytail-audit`, `ponytail-debt` | DietrichGebert/ponytail (MIT, commit `ebd8654`) | El cambio completo más pequeño: reutilizar el proyecto, la stdlib o una dependencia ya instalada; niveles lite/full/ultra. Revisión de cambios, auditoría del repo y lista de comentarios `shortcut:` | Solo las skills, sin el plugin ni sus hooks en Node. Los informes salen en el idioma del usuario. Descartadas `-gain` (cifras del benchmark del autor) y `-help` |
| `tool-research` | `tool-finder` | PaulRBerg/agent-skills (MIT, commit `bacb99d`) | Busca, compara y recomienda librerías, CLIs, extensiones, bases de datos o skills con fuentes primarias; primero mira si basta la stdlib o lo instalado | Quitada la cabecera `coordination: exempt` del autor y `agents/openai.yaml`; añadidos `winget`/`scoop` para Windows y responder en el idioma del usuario |
| `lecta` | `setup` | propia | Mira el proyecto, pregunta preferencias una vez y propone qué instalar | — |

Prioridades entre skills: ver [packs.md](plugins/lecta/skills/setup/references/packs.md).

---

## 🟡 Candidatas por área

### Investigación de herramientas
| Skill | Repo | Para qué | Nota |
|---|---|---|---|
| `tech-selection-research` | aAAaqwq/AGI-Super-Team (MIT, 121★) | Selección de tecnología: Quick Scan, Shortlist, Decision Pack (con ADR y plan de PoC), Trend Update; jerarquía de fuentes y etiquetas `Verified`/`Inference`/`Needs PoC` | Script de matriz revisado (solo local, sin red). Solo se lanza con `/`. ⚠ El Decision Pack gasta 40-60 % del contexto |
| `supply-chain-risk-auditor` | trailofbits/skills (CC-BY-SA, 8.5k★) | Riesgo de las dependencias ya puestas (npm, PyPI, Go): avisos, repos abandonados, un solo publicador, scripts de instalación | Necesita `uv` y `gh` autenticado. No instala ni ejecuta el proyecto |
| `context7-mcp` / `context7-cli` | upstash/context7 (MIT, 65k★) | Documentación actual y por versión de una librería | ⚠ Manda las consultas a los servidores de Upstash |
| `research` | dwmkerr/claude-toolkit (MIT, 24★) | Investigación técnica genérica con 2-3 fuentes por opción | `tool-finder` hace lo mismo mejor |

| | `tool-finder` ✅ | `tech-selection-research` | `supply-chain-risk-auditor` | `context7` |
|---|---|---|---|---|
| Responde a | ¿Qué uso? | ¿Adoptamos esta tecnología? | ¿Son seguras las que ya uso? | ¿Cómo se usa la versión X? |
| Coste de contexto | Bajo | Alto | Medio | Bajo |
| Servicios externos | Solo búsquedas | Solo búsquedas | Registros y GitHub | **Upstash** |

### Planificación y diseño
| Skill | Repo | Para qué | Nota |
|---|---|---|---|
| `writing-plans` | obra/superpowers | Convierte un diseño en microtareas con archivos y comandos exactos | Solo texto; candidata fuerte |
| `grill-with-docs` / `grill-me` | mattpocock/skills | Te entrevista sobre el diseño y mantiene un glosario y ADRs | |
| `doubt-driven-development` | addyosmani/agent-skills | Revisor adversarial antes de decisiones arriesgadas | |
| `spec-driven-development` | addyosmani/agent-skills | Requisitos vivos en git y tareas ordenadas | |
| `brainstorming` | obra/superpowers | Preguntas y diseño antes de programar | ⚠ trae un servidor web propio (Node) |

### Pruebas y revisión
| Skill | Repo | Para qué | Nota |
|---|---|---|---|
| `requesting-code-review` / `receiving-code-review` | obra/superpowers | Revisión por un subagente limpio; procesar comentarios sin obedecer a ciegas | Claude Code ya trae `/code-review` |
| `mutation-testing` | trailofbits/skills (CC-BY-SA) | Comprueba si las pruebas detectarían fallos de verdad | |
| `webapp-testing` | anthropics/skills | Pruebas de webs con Playwright | Solo web |
| `playwright-cli` | microsoft/playwright-cli | Navegador desde la terminal | Solo web |

### Calidad y arquitectura
| Skill | Repo | Nota |
|---|---|---|
| `improve-codebase-architecture` | mattpocock/skills | Busca fricción y propone refactors |
| `code-simplification` | addyosmani/agent-skills | Claude Code ya trae `/simplify` |
| `clean-architecture` · `kent-beck-style` | nathankim0/clean-architecture-skills | Repo pequeño |

### Git y versiones
| Skill | Repo | Para qué |
|---|---|---|
| `changelog-generator` | ComposioHQ/awesome-claude-skills | Notas de versión a partir de los commits |
| `open-sourcing` | trailofbits/skills | Auditar secretos y licencia antes de hacer público un repo |

### Documentación y Obsidian
| Skill | Repo | Nota |
|---|---|---|
| `obsidian-bases` · `json-canvas` · `defuddle` · `obsidian-cli` | obsidianmd/obsidian-skills (oficial) | Fiables por origen; falta leerlas |
| `documentation-engineer` (subagente) | rohitg00/awesome-claude-code-toolkit | Contrasta la documentación con el código |
| `claude-obsidian` | AgriciDaniel/claude-obsidian | «Segundo cerebro» para un vault personal |

### Seguridad
| Skill | Repo |
|---|---|
| `static-analysis` · `semgrep-rule-creator` · `insecure-defaults` · `differential-review` | trailofbits/skills |
| `owasp-security` | agamm/claude-code-owasp |

Claude Code ya trae `/security-review`.

### Web y diseño
| Skill | Repo |
|---|---|
| `frontend-design` · `canvas-design` | anthropics/skills |
| `react-best-practices` · `web-design-guidelines` | vercel-labs/agent-skills |
| `impeccable` | pbakaus (⚠ trae un hook en Rust) |

### DevOps y bases de datos
| Skill | Repo |
|---|---|
| `dockerfile-generator` · `github-actions-validator` | akin-ozer/cc-devops-skills |
| `supabase-postgres-best-practices` | supabase/agent-skills |

### Contexto y tokens
| Herramienta | Repo | Nota |
|---|---|---|
| Graphify | Graphify-Labs/graphify | Grafo del código; solo para repos grandes; instala paquete Python y hooks |
| caveman | juliusbrussee | Respuestas telegráficas |
| context-compression | muratcankoylan | Compactación estructurada del contexto |

---

## ⛔ Descartadas

| Qué | Motivo |
|---|---|
| Plugin completo `obra/superpowers` | Su hook de inicio de sesión empuja a ramas y worktrees. Se usan skills sueltas |
| `using-git-worktrees` · `finishing-a-development-branch` · `git-workflow-and-versioning` | Imponen un flujo de git |
| git-guardrails original | Bloquea todo `git push`. Sustituido por `git-guard` |
| `handoff` original | Escribe en la carpeta temporal. Sustituido por la `handoff` de `essentials` |
| `subagent-driven-development` | Lanza muchos subagentes; caro para proyectos pequeños |
| `tech-research` (psylch, 2★) | Usa Grok con la sesión del navegador y DeepWiki (terceros) y lanza equipos de agentes |
| `tech-stack-evaluator` (alirezarezvani) | Pensado para empresas: coste total a 5 años, nubes, pesos fijos |
| `translate-bridge` | Manda cada prompt a una API externa de traducción |
| `claude-code-obsidian` (az9713) · `util-research-library` · `research-guide` | Sin licencia y casi sin uso |
