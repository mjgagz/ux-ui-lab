# Laboratorio UX/UI

Skill para Codex, Claude Code y Google Antigravity con 15 especialistas de interfaz, cuatro perfiles transversales y un banco de casos para mejorar criterios con evidencia. Python 3.10 o posterior es suficiente para el evaluador de HTML.

## Usarlo en Codex, Claude Code o Google Antigravity

Abre la raíz del laboratorio o copia las carpetas indicadas a la raíz del proyecto que quieras revisar. Adjunta la captura de referencia si quieres recorrer el ciclo de comparación y mejora visual.

| Entorno | Carpetas de la skill y los especialistas | Invocación |
|---|---|---|
| Codex | `.agents/skills/ux-ui-revision/` y `.codex/agents/` | `$ux-ui-revision` |
| Claude Code | `.claude/skills/ux-ui-revision/`, `.claude/agents/`, `.agents/skills/ux-ui-revision/` y `.codex/agents/` | `/ux-ui-revision` |
| Google Antigravity | `.agents/skills/ux-ui-revision/`, `.agents/agents/` y `.codex/agents/` | `/ux-ui-revision` en la app o CLI; en la IDE, pide «Usa la skill ux-ui-revision» |

La [skill compartida](.agents/skills/ux-ui-revision/SKILL.md) y el [catálogo de especialistas](.agents/skills/ux-ui-revision/references/especialistas.md) son la referencia del flujo. Los perfiles nativos enlazan a la misma fuente en `.codex/agents/`; no mantengas tres copias de las instrucciones. Los nombres de Codex usan guiones bajos y los de Claude Code y Antigravity usan guiones.

> Usa ux-ui-revision en Configuración de CN012. Compara la vista con la captura adjunta, corrige los desajustes dentro del alcance y verifica el antes y el después. Si el foco del menú lateral requiere un diagnóstico separado, consulta solo al especialista de sidebar y drawer. El agente principal aplica y verifica el ajuste.

Si tu entorno no dispone de subagentes o navegador, sigue lo que puedas del flujo y marca como pendientes las verificaciones que no hayas realizado. La auditoría por sí sola no autoriza modificar archivos.

Documentación: [Codex](https://learn.chatgpt.com/docs/build-skills), [Claude Code](https://code.claude.com/docs/en/skills), [subagentes de Claude Code](https://code.claude.com/docs/en/sub-agents), [Antigravity](https://antigravity.google/docs/skills) y [subagentes de Antigravity](https://antigravity.google/docs/subagents).

| Perfil | Encargo |
|---|---|
| `ux_teclado` | Foco, teclado y controles compuestos |
| `ux_decisiones` | Claridad de la siguiente acción y carga de decisión, incluida la ley de Hick |
| `ux_objetivos` | Tamaño efectivo, separación y precisión del toque, incluida la ley de Fitts |
| `ux_recuperacion` | Mensajes, confirmaciones y reintentos |

Cada especialista trae un criterio de aceptación para el área que revisa. Cuando el problema esté corregido y el caso pase, conserva la prueba como regresión. Los estándares y estudios transversales están en [los criterios de revisión](.agents/skills/ux-ui-revision/references/criterios.md).

### Definición guiada: de una idea a un trabajo listo para desarrollar

Usa este modo cuando tengas una idea, pero quieras decidir el alcance y el resultado antes de tocar el código. El agente hace una pregunta por turno, aprovecha lo ya respondido, recomienda una opción cuando ayuda y cierra con una ficha breve para tu aprobación.

- **Codex:** `Usa $ux-ui-revision en modo definición guiada: quiero simplificar la entrega de material en móvil.`
- **Claude Code y Antigravity (app o CLI):** `/ux-ui-revision modo definición guiada: quiero simplificar la entrega de material en móvil.`
- **Antigravity (IDE):** pide «Usa la skill ux-ui-revision en modo definición guiada» seguido de tu idea.

Si solo quieres definir, recibirás la ficha, no cambios en el proyecto. Para empezar a desarrollar responde «Apruebo, implementa». Consulta el [método y el ejemplo de entrevista](.agents/skills/ux-ui-revision/references/definicion-guiada.md).

### Modo ahorro para capturas

Añade `modo ahorro` a la invocación de la skill en cualquiera de los tres entornos. Ejemplo: «Usa ux-ui-revision en modo ahorro para la vista de Solicitudes a 390 px. Compara con la captura adjunta y corrige las diferencias importantes sin cambiar el flujo».

El modo limita la ejecución a una vista, hasta dos rondas y hasta tres capturas nuevas en total. Usa una segunda ronda solo si queda una diferencia importante. No amplía el alcance sin autorización. Estos límites controlan el trabajo, no garantizan un consumo fijo de tu plan.

## Ejecutarlo en local

```sh
python scripts/lab.py test
python scripts/lab.py propose
python scripts/lab.py audit ruta/a/fragmento-renderizado.html
```

`audit` imprime los hallazgos de las reglas activas con su número de línea. Analiza HTML renderizado. El detector de opciones exige el marcador `data-ux-choice="single"` que declara la intención del grupo. El de estados exige `data-ux-status` en el nodo cuyo texto cambia. Verifica con navegador el comportamiento del foco, los mensajes dinámicos, el contraste y los recorridos reales.

## Evolución en GitHub

Sube el contenido de la carpeta, incluidos `.github`, `.agents` y `.codex`. Activa Actions y permite que GitHub Actions cree pull requests si la política de tu cuenta lo permite. Los flujos usan el token temporal del repositorio. La evaluación de PR tiene permiso de lectura. El flujo de propuestas puede publicar una rama y abrir un borrador. La programación es semanal y también admite ejecución manual desde Actions.

El flujo toma una candidata de `evals/rules.json`, exige que detecte sus fallos y respete sus controles, y comprueba el resultado caso por caso frente a las reglas activas. Solo propone activarla cuando mejora los grupos de desarrollo y validación y conserva todos los aciertos previos. El borrador modifica el inventario de reglas activas. La revisión y la fusión quedan a cargo de la persona mantenedora.

El banco inicial tiene 12 casos de marcado y dos candidatas en espera. Se probó la activación local de ambas. Cuando la cola se agota, el flujo espera nuevos casos y detectores. Los 19 perfiles están disponibles para revisión en los tres entornos. La automatización de GitHub evalúa las reglas de HTML del banco.

### Agregar una mejora

1. Parte de una observación de uso, un fallo reproducible o un cambio publicado por una fuente primaria.
2. Agrega al menos un fallo y un control por cada grupo de casos en `evals/cases.json`. El conjunto de validación debe contemplar un escenario diferente al usado para escribir el detector.
3. Implementa el detector en `scripts/ux_checks.py` y registra su identificador en `candidates`. Ejecuta `python scripts/lab.py propose` y revisa los casos afectados.
4. Integra la candidata y sus casos con revisión normal. El flujo evaluará si procede activar el detector. Para ensayar todo localmente, usa `python scripts/lab.py propose --apply` en una copia o rama de trabajo.

Si el criterio requiere comportamiento real, registra el escenario y el control junto al componente. Usa una prueba de navegador para foco, eventos, movimiento y estados asíncronos. Usa una tarea de usuario cuando quieras comprobar comprensión, tiempo o precisión.

[Agentes de Codex](https://learn.chatgpt.com/docs/agent-configuration/subagents) · [Skills de Codex](https://learn.chatgpt.com/docs/build-skills) · [Programación de GitHub Actions](https://docs.github.com/en/actions/reference/workflows-and-actions/events-that-trigger-workflows#schedule)
