# Lecta

[English](README.md) · **Español**

Un catálogo curado y revisado de skills para [Claude Code](https://docs.claude.com/en/docs/claude-code), agrupadas
en paquetes pequeños que se instalan por proyecto. *Lecta* significa en latín «escogida, seleccionada».

Hay miles de skills y casi ninguna está revisada. Lecta se queda con unas pocas, lee cada archivo antes de
publicar una, dice exactamente qué se cambió respecto al original y las vuelve a comprobar cada semana.

## Instalación

```
/plugin marketplace add Fulish-code/Lecta
/plugin install lecta@lecta
```

Después, en un proyecto, ejecuta `/lecta:setup`. Mira el proyecto, te pregunta tus preferencias una sola vez (las
guarda en `~/.claude/lecta-preferences.md`), propone unos pocos paquetes e instala solo lo que apruebes.

O instala los paquetes directamente, por proyecto:

```
claude plugin install essentials@lecta --scope project
```

## Paquetes

| Paquete | Qué trae |
|---|---|
| `lecta` | `/lecta:setup`: el asistente que elige paquetes para un proyecto |
| `essentials` | `verification-before-completion`, `systematic-debugging`, `receiving-code-review`, `handoff` (archivo de traspaso entre sesiones, `RETOMAR.md` si hablas español) |
| `git-guard` | Hook que bloquea órdenes de git destructivas (push forzado, `reset --hard`, `clean -f`, `branch -D`...) y permite el push normal. Requiere Python 3 |
| `tdd` | `test-driven-development` |
| `obsidian` | `obsidian-markdown`, `obsidian-bases`, `json-canvas` |
| `ponytail` | `ponytail`, `ponytail-debt`: el cambio completo más pequeño y la lista de atajos tomados |
| `ponytail-reports` | `ponytail-review`, `ponytail-audit`: revisión de un cambio o auditoría del repo entero, a petición |
| `planning` | `writing-plans`: planes de implementación exactos y con la prueba primero · `doubt-driven-development`: revisión adversarial de decisiones arriesgadas |
| `grill` | `grill-me`, `grill-with-docs`, `grilling`, `domain-modeling`: entrevistas de diseño, glosario y ADRs |
| `tool-research` | `tool-finder`: elegir librerías y herramientas con fuentes primarias |

Para empezar: `essentials` + `git-guard`, y `tdd` si el proyecto tiene pruebas.

La lista completa, con candidatas, descartadas y sus motivos, está en el [catálogo](CATALOGO.md).

## Principios

- **Revisadas:** cada archivo publicado se leyó. Nada de llamadas de red ocultas ni hooks que no pediste.
- **Neutral con git:** nada impone ramas, pull requests ni un formato de commits.
- **Sin terceros sin preguntar:** nada manda tu código ni tus prompts a un servicio externo por su cuenta.
- **Pocas skills por proyecto:** de 4 a 8. Más inflan el contexto.
- **Con créditos:** cada skill conserva su licencia original y dice de dónde viene ([licenses/](licenses/)).

Las skills están en inglés (como sus originales), pero responden en el idioma del usuario.

## git-guard en Windows

El hook ejecuta `python3`. Si en tu PATH solo está `python`, instala en modo copia con `/lecta:setup` (usa
`python`) o crea un alias `python3`.

## Mantenimiento

Cómo se revisan las skills y cómo es la revisión semanal: [MANTENIMIENTO.md](MANTENIMIENTO.md). Registro de
revisiones: [reviews/](reviews/). Las sugerencias son bienvenidas como issues.

## Licencia

Archivos propios de Lecta: MIT ([LICENSE](LICENSE)). Las skills de terceros conservan su licencia, todas MIT; ver
[licenses/](licenses/) y el `LICENSE-*.txt` de cada paquete.

---

Hecho con ayuda de Claude (Anthropic).
