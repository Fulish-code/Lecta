# Mantenimiento de Lecta

[English](MAINTAINING.md) · **Español**

## Revisar una candidata

1. Leer entero `SKILL.md`, cada archivo de `references/`, cada script y cada hook. Mirar `allowed-tools`.
2. Mirar el repositorio: licencia (tiene que permitir redistribuir), estrellas, última actividad, si está archivado.
3. Descartarla si impone un flujo de git, manda código o prompts a terceros sin preguntar, o trae un hook que
   cambia el comportamiento más allá de lo que dice.
4. Si pasa, copiarla al paquete que toque en `plugins/<paquete>/skills/`, solo con cambios genéricos (nada
   específico de un proyecto), y copiar su licencia como `LICENSE.txt` dentro de la carpeta de la skill, como `plugins/<paquete>/LICENSE-<origen>.txt` y en `licenses/`.
5. Actualizar los dos catálogos (`CATALOG.md`, `CATALOGO.md`), la tabla de paquetes de `plugins/lecta/skills/setup/SKILL.md` si
   cambian los paquetes, y añadir una entrada en `reviews/`.
6. Ejecutar `claude plugin validate .` antes de commitear.

## Revisión semanal

1. **Skills publicadas:** para cada origen, mirar los cambios desde la última revisión
   (`gh api repos/<repo>/commits?since=<fecha>&path=<ruta de la skill>`). Si una skill cambió, leer el diff; si
   mejora y cumple los criterios, actualizar la copia de aquí.
2. **Candidatas:** comprobar que siguen vivas (estrellas, última actividad, archivado). Marcar ⛔ las abandonadas.
3. **Novedades y reemplazos:** buscar (skills.sh, r/ClaudeCode, Hacker News, Anthropic, Trail of Bits, Vercel,
   Microsoft) skills nuevas que mejoren o sustituyan algo de aquí. Añadirlas como 🟡 con su motivo.
4. **Claude Code:** ver si alguna novedad integrada (skills, hooks, comandos) deja obsoleta una skill de Lecta,
   como pasó con `/code-review`, `/simplify` y `/security-review`.
5. Apuntar el resultado en `reviews/AAAA-MM-DD.md`.
