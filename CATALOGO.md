# Catálogo de Lecta

[English](CATALOG.md) · **Español**

Estados: ✅ revisada y publicada en Lecta · 🟡 candidata (el repositorio existe, sin revisar a fondo) · ⛔ descartada.

Estrellas, licencias y actividad comprobadas en GitHub el 2026-12-03. «Revisada» quiere decir que se leyó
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
| `ponytail` · `ponytail-reports` | `ponytail`, `ponytail-debt` · `ponytail-review`, `ponytail-audit` | DietrichGebert/ponytail (MIT, commit `ebd8654`) | El cambio completo más pequeño: reutilizar el proyecto, la stdlib o una dependencia ya instalada; niveles lite/full/ultra. Revisión de cambios, auditoría del repo y lista de comentarios `shortcut:` | Solo las skills, sin el plugin ni sus hooks en Node. Los informes salen en el idioma del usuario. Descartadas `-gain` (cifras del benchmark del autor) y `-help`. Partido en dos paquetes para que los informes no cuenten en el límite de skills |
| `tool-research` | `tool-finder` | PaulRBerg/agent-skills (MIT, commit `bacb99d`) | Busca, compara y recomienda librerías, CLIs, extensiones, bases de datos o skills con fuentes primarias; primero mira si basta la stdlib o lo instalado | Quitada la cabecera `coordination: exempt` del autor y `agents/openai.yaml`; añadidos `winget`/`scoop` para Windows y responder en el idioma del usuario |
| `essentials` | `receiving-code-review` | obra/superpowers (commit `22f0b46`) | Verificar cada comentario de revisión contra el código antes de aplicarlo; rebatir con motivos, sin obediencia ciega ni halagos | Quitada una referencia al archivo de instrucciones de superpowers |
| `obsidian` | `obsidian-bases`, `json-canvas` | obsidianmd/obsidian-skills (oficial, commit `9c9560a`) | Vistas `.base` (tablas, tarjetas, filtros, fórmulas) y mapas `.canvas` (nodos, aristas, grupos) | Ninguno |
| `planning` | `writing-plans` | obra/superpowers (commit `22f0b46`) | Convierte una especificación en tareas pequeñas con archivos, firmas, pruebas y comandos exactos, con autorrevisión | Sin worktrees ni otras skills de superpowers; planes en `docs/plans/`; los commits siguen las reglas del proyecto; los dos modos de ejecución explicados dentro |
| `planning` | `doubt-driven-development` | addyosmani/agent-skills (MIT, commit `e997ac5`) | Revisión adversarial en contexto limpio de las decisiones arriesgadas: CLAIM → EXTRACT → DOUBT → RECONCILE → STOP, máximo 3 ciclos | Solo con `/` (cada ciclo lanza un subagente); sin las personas ni la referencia de orquestación del autor; la segunda opinión con otro modelo se ofrece una vez y solo con un sí explícito, porque manda el código a terceros |
| `grill` | `grilling`, `grill-me`, `grill-with-docs`, `domain-modeling` | mattpocock/skills (MIT, commit `6f7f783`; `domain-modeling` en `8755a4c`) | Entrevista de diseño por rondas con respuesta recomendada para cada pregunta; `domain-modeling` mantiene `GLOSSARY.md` y ADRs mínimos | Ninguno, salvo los nombres de las skills dentro del plugin |
| `lecta` | `setup` | propia | Mira el proyecto, pregunta preferencias una vez y propone qué instalar | — |

Prioridades entre skills: ver [setup/SKILL.md](plugins/lecta/skills/setup/SKILL.md) (sección 3).

---

## 🟡 Candidatas por área

### Investigación de herramientas
| Skill | Repo | Para qué | Nota |
|---|---|---|---|
| `tech-selection-research` | aAAaqwq/AGI-Super-Team (MIT, 121★) | Selección de tecnología: Quick Scan, Shortlist, Decision Pack (con ADR y plan de PoC), Trend Update; jerarquía de fuentes y etiquetas `Verified`/`Inference`/`Needs PoC` | Script de matriz revisado (solo local, sin red). Solo se lanza con `/`. ⚠ El Decision Pack gasta 40-60 % del contexto |
| `supply-chain-risk-auditor` | trailofbits/skills (CC-BY-SA, 8.5k★) | Riesgo de las dependencias ya puestas (npm, PyPI, Go): avisos, repos abandonados, un solo publicador, scripts de instalación | Necesita `uv` y `gh` autenticado. No instala ni ejecuta el proyecto |
| `context7-mcp` / `context7-cli` | upstash/context7 (MIT, 65k★) | Documentación actual y por versión de una librería | ⚠ Manda las consultas a los servidores de Upstash |
| `research` | dwmkerr/claude-toolkit (MIT, 24★) | Investigación técnica genérica con 2-3 fuentes por opción | `tool-finder` hace lo mismo mejor; `ark-research` (mckinsey/agents-at-scale-ark) es una copia casi idéntica |

| | `tool-finder` ✅ | `tech-selection-research` | `supply-chain-risk-auditor` | `context7` |
|---|---|---|---|---|
| Responde a | ¿Qué uso? | ¿Adoptamos esta tecnología? | ¿Son seguras las que ya uso? | ¿Cómo se usa la versión X? |
| Coste de contexto | Bajo | Alto | Medio | Bajo |
| Servicios externos | Solo búsquedas | Solo búsquedas | Registros y GitHub | **Upstash** |

### Planificación y diseño
| Skill | Repo | Para qué | Nota |
|---|---|---|---|
| `spec-driven-development` | addyosmani/agent-skills | Requisitos vivos en git y tareas ordenadas | Más para proyectos con especificación |
| `brainstorming` | obra/superpowers | Preguntas y diseño antes de programar | ⚠ trae un servidor web propio (scripts Node): revisar o quedarse solo con `SKILL.md` |

### Pruebas y revisión
| Skill | Repo | Para qué | Nota |
|---|---|---|---|
| `requesting-code-review` | obra/superpowers | Revisión por un subagente limpio | Claude Code ya trae `/code-review`; `receiving-code-review` ya está en `essentials` |
| `diagnosing-bugs` | mattpocock/skills | Depuración guiada | Se solapa con `systematic-debugging` |
| `code-review` | mattpocock/skills (942k instalaciones) | Revisa el diff con dos subagentes: estándares y fidelidad a la especificación | Se solapa con `/code-review` de Claude Code |
| `code-review-and-quality` | addyosmani/agent-skills | Revisión antes de fusionar en 5 ejes con severidades estilo Google | Se solapa con `/code-review` |
| `review-walkthrough` | trailofbits/skills (CC-BY-SA) | Recorrido HTML de los cambios de una rama para leerlos | Útil para cambios grandes hechos con IA |
| `browser-testing-with-devtools` | addyosmani/agent-skills | DOM, consola, red y Core Web Vitals con Chrome DevTools MCP | Solo web; trae MCP |
| `mutation-testing` | trailofbits/skills (8k★, CC-BY-SA) | Comprueba si las pruebas detectarían fallos de verdad | |
| `webapp-testing` | anthropics/skills | Pruebas de webs con Playwright | Solo proyectos web |
| `playwright-cli` · `playwright-best-practices` · `playwright-skill` | microsoft/playwright-cli (15k★) · currents-dev (443★) · lackeyjb (3k★) | Navegador desde la terminal / buenas prácticas / capturas | Solo web |

### Calidad y arquitectura
| Skill | Repo | Para qué | Nota |
|---|---|---|---|
| `improve-codebase-architecture` | mattpocock/skills | Busca fricción arquitectónica y propone refactors en un informe HTML | ⚠ Depende de otras 3 skills (`codebase-design`, `domain-modeling`, `grilling`) y el informe carga Tailwind y Mermaid desde CDN. Revisada el 2026-11-27: pendiente de adaptar |
| `code-simplification` | addyosmani/agent-skills | Simplificar sin cambiar el comportamiento | Claude Code ya trae `/simplify` |
| `clean-architecture` · `kent-beck-style` | nathankim0/clean-architecture-skills (119★) | Dirección de dependencias, diseño simple | |
| `ub-quality` | robert-hoffmann/uncle-bob (37★) | Calidad al estilo Uncle Bob (Clean Code), acotada al código tocado | Repo pequeño |
| `clean-code` | absolutelyskilled | Clean Code, SOLID y TDD en un solo `SKILL.md` ligero | Alternativa ligera a las de Uncle Bob; falta comprobar el repo |
| `clean-general` · `clean-names` · `clean-tests` · `boy-scout` | ertugrul-dmr | Reglas numeradas de Clean Code (G5–G36, N1–N7, T1–T9) | Solo Python y TypeScript |

### Git y versiones
| Skill | Repo | Para qué | Nota |
|---|---|---|---|
| `changelog-generator` | ComposioHQ/awesome-claude-skills (80k★) | Notas de versión a partir de los commits | Útil si se versiona con etiquetas `vX.Y.Z` |
| `open-sourcing` | trailofbits/skills | Auditar secretos, licencia, etc. antes de hacer público un repo | Para cuando un proyecto se publique |

### Documentación y Obsidian
| Skill | Repo | Para qué | Nota |
|---|---|---|---|
| `defuddle` · `obsidian-cli` | obsidianmd/obsidian-skills (oficial) | Limpiar webs a Markdown, controlar Obsidian | Necesitan herramientas externas (CLI de defuddle, CLI de Obsidian); falta leerlas |
| `developer-docs-framework` | anivar/developer-docs-framework (19★, licencia sin declarar) | Diátaxis + guías de estilo, plantillas y checklist | Repo pequeño y nuevo |
| `documentation-engineer` (subagente) | rohitg00/awesome-claude-code-toolkit (2.8k★) | Contrasta la documentación con el código real | Sin actividad desde 2026-05 |
| `docs-create-local` · `obsidian-master-skill` | julianobarbosa/claude-code-skills (17★) | Guardar docs externas en local / skill única de Obsidian | Repo pequeño |
| `claude-obsidian` | AgriciDaniel/claude-obsidian (16k★) | «Segundo cerebro» que ingiere fuentes al vault | Para un vault personal, no para proyectos de código |

Sobre la estructura Diátaxis (`docs/tutorials`, `how-to`, `reference`, `explanation`, `adr/`): sirve para proyectos
nuevos con documentación para otros. Si el proyecto ya tiene su propio cuaderno de decisiones, no conviene
reestructurarlo: ya cumple la idea del ADR.

### Seguridad
| Skill | Repo | Para qué |
|---|---|---|
| `static-analysis` · `semgrep-rule-creator` · `insecure-defaults` · `differential-review` · `audit-context-building` · `yara-authoring` | trailofbits/skills | Auditoría SAST con CodeQL/Semgrep, reglas propias, revisión de cambios |
| `owasp-security` | agamm/claude-code-owasp (463★) | OWASP Top 10:2025, ASVS, LLM |
| `snyk-fix` | snyk/studio-recipes (72★) | Corregir vulnerabilidades con Snyk (requiere cuenta) |
| `awesome-skills-security` | Eyadkelleh (415★, sin licencia) | Payloads y agentes de pentest; solo laboratorios autorizados |

Claude Code ya trae `/security-review`.

### Web, UI y diseño
| Skill | Repo |
|---|---|
| `frontend-design` · `canvas-design` | anthropics/skills (201k★) |
| `react-best-practices` · `web-design-guidelines` · `composition-patterns` | vercel-labs/agent-skills (35k★) |
| `ui-ux-pro-max` | nextlevelbuilder (154k★) |
| `impeccable` | pbakaus (117k★); ⚠ trae un hook en Rust: revisar |

### DevOps, Linux y bases de datos
| Skill | Repo |
|---|---|
| `dockerfile-generator` · `terraform-validator` · `github-actions-validator` | akin-ozer/cc-devops-skills (345★) |
| `kubernetes-skill` | LukasNiessen (480★) |
| `sysadmin-security` · `sysadmin-diagnose` | HermeticOrmus (9★) |
| `supabase-postgres-best-practices` | supabase/agent-skills (3k★) |
| `postgresql-best-practices` | microsoft/postgres-skills (61★; trae servidor MCP) |

### Contexto y tokens
| Herramienta | Repo | Nota |
|---|---|---|
| Graphify | Graphify-Labs/graphify (153k★) | Grafo del código con Tree-sitter. Solo merece la pena en repos grandes (cientos de archivos); instala paquete Python y hooks |
| code-review-graph | tirth8205 (32k★) | Igual, orientado a PRs; 30 herramientas MCP |
| GitNexus | abhigyanpatwari (48k★, licencia dudosa) | Grafo de llamadas para refactors |
| caveman | juliusbrussee (123k★) | Respuestas telegráficas y compresión de salidas |
| lean-ctx | yvgude (3.9k★) | Caché de lecturas y compresión (MCP) |
| context-compression | muratcankoylan (18k★) | Compactación estructurada del contexto |

### Meta y productividad
| Skill | Repo | Nota |
|---|---|---|
| `skill-creator` | anthropics/skills | Crear y mejorar skills; en algunos entornos ya viene como `anthropic-skills:skill-creator` |
| `mcp-builder` | anthropics/skills | Para crear servidores MCP |
| `docx` / `pdf` / `xlsx` / `pptx` | anthropics/skills | Documentos de Office y PDF; en algunos entornos ya vienen como `anthropic-skills:*` |
| `research` / `research-deep` | Weizhena/Deep-Research-skills (2.6k★) | Investigación general; en algunos entornos ya existe `anthropic-skills:deep-research` |

### Con hype sostenido (sin probar)

Tuvieron hype hace semanas o meses y siguen activos (comprobado en GitHub el 2026-12-03). **Nadie los ha probado
ni revisado a fondo**: son ideas de qué podría servir según el proyecto.

| Qué | Repo | Para qué tipo de proyecto | Nota |
|---|---|---|---|
| `taste-skill` | Leonxlnx/taste-skill (MIT, 125k★, desde 2026-02) | Webs y UI: dirección de arte, imágenes de referencia y comprobación en el navegador en vez de diseño genérico | Una sola skill; trae `install.sh` (no hace falta usarlo) |
| `diagram-design` | cathrynlavery/diagram-design (MIT, 78k★, desde 2026-04) | Documentación con diagramas: 54 tipos de diagrama en SVG editorial en vez de Mermaid | Plugin con scripts de Python para generar ejemplos; revisar qué se ejecuta |
| `i-have-adhd` | ayghri/i-have-adhd (MIT, 64k★, desde 2026-05) | Cualquiera: respuestas con lo importante primero, sin enterrarlo | ⚠ Trae hooks «always-on» que se inyectan en cada sesión; usar solo la skill |
| `find-skills` | vercel-labs/skills (MIT, 42k★, 4,3M instalaciones según skills.sh) | Buscar skills para el proyecto | Se solapa con `tool-finder` y con `/lecta:setup`; el CLI `npx skills` instala en global |
| `claude-seo` | AgriciDaniel/claude-seo (MIT, 34k★, desde 2026-02) | Webs públicas: SEO técnico, schema, E-E-A-T | 29 sub-skills y 20 subagentes: pesado; el autor lo promociona él mismo |
| Everything Claude Code (ECC) | affaan-m/ECC (MIT, 316k★) | Arnés completo: skills, memoria, seguridad, investigación | ⚠ Enorme y con hooks: como mucho, sacar skills sueltas |
| `claude-code-best-practice` | shanraisshan (MIT, 70k★) | Guía de referencia, no skill | Para leer, no para instalar |
| Directorio oficial de plugins | anthropics/claude-plugins-official (Apache-2.0, 49k★) | Plugins revisados por Anthropic | Fuente a vigilar en cada revisión |
| MiroFish | 666ghj/MiroFish (AGPL-3.0, 87k★, #1 en Trending en marzo de 2026) | Simulaciones y predicciones con enjambres de agentes | No es una skill sino una aplicación; AGPL (no se puede meter en Lecta); sin push desde 2026-10-16; no publica ninguna medida de acierto |

Cargar MCPs según se necesiten: no se encontró ningún repo con hype sostenido. Hay proyectos pequeños
(`Consiliency/pmcp`, 24★, activo; `sitbon/magg`, 143★; `anaisbetts/mcp-installer`, 1,5k★, parado desde 2024).
Claude Code 2.1.332 ya permite que los servidores MCP traigan skills (beta).

---

## ⛔ Descartadas

| Qué | Motivo |
|---|---|
| Plugin completo `obra/superpowers` | Su hook de inicio de sesión empuja a ramas y worktrees. Se usan skills sueltas |
| `using-git-worktrees` · `finishing-a-development-branch` · `pr` · `git-workflow-and-versioning` | Imponen un flujo de git (ramas, PRs o reglas propias de commits) |
| git-guardrails original | Bloquea todo `git push`. Sustituido por `git-guard` |
| `handoff` original | Escribe en la carpeta temporal. Sustituido por la `handoff` de `essentials` |
| `subagent-driven-development` | Lanza muchos subagentes; caro para proyectos pequeños |
| `clean-code-skills` (hatlesswizard, 5★) · `martin-clean-code` (5★) | Clean Code de Uncle Bob, pero casi sin uso; la de ertugrul-dmr es solo para Python/TS. Para ese estilo, mejor `ub-quality` |
| `tech-research` (psylch, 2★) | Usa Grok con la sesión del navegador y DeepWiki (terceros) y lanza equipos de agentes |
| `tech-stack-evaluator` (alirezarezvani) | Pensado para empresas: coste total a 5 años, nubes, pesos fijos |
| `util-research-library` (dawiddutoit) · `research-guide` (beshkenadze) | 2-4★ y sin licencia |
| `claude-code-obsidian` (az9713, 4★) | Casi abandonado y sin licencia |
| `translate-bridge` (xiaobaaaa, 1★) | Traduce cada prompt con una API externa (o Ollama): manda los prompts a terceros. La pérdida real al trabajar en español es pequeña |
| `claude-english-buddy-for-claude` (xiaolai, 36★) | Obliga a escribir en inglés |
