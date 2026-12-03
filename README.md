# Laboratorio UX/UI

Skill de Codex con 15 especialistas de interfaz, cuatro perfiles transversales y un banco de casos para mejorar criterios con evidencia. Python 3.10 o posterior es suficiente para el evaluador de HTML.

## Usarlo en Codex

Abre esta carpeta como proyecto o copia `.agents/skills/ux-ui-revision/` y los perfiles de `.codex/agents/` al proyecto que quieras revisar. Consulta el [catálogo de 15 especialistas](.agents/skills/ux-ui-revision/references/especialistas.md) y elige el perfil según la tarea.

> Usa $ux-ui-revision en Configuración de CN012. Delega a ui_navbar la navegación entre pestañas, a ui_sistema_tokens la comparación entre claro y oscuro y a ux_recuperacion el fallo de respaldo. Devuelve los pasos para reproducir, el criterio de aceptación y un caso de control para cada hallazgo.

| Perfil | Encargo |
|---|---|
| `ux_teclado` | Foco, teclado y controles compuestos |
| `ux_decisiones` | Claridad de la siguiente acción y carga de decisión, incluida la ley de Hick |
| `ux_objetivos` | Tamaño efectivo, separación y precisión del toque, incluida la ley de Fitts |
| `ux_recuperacion` | Mensajes, confirmaciones y reintentos |

Cada especialista trae un criterio de aceptación para el área que revisa. Cuando el problema esté corregido y el caso pase, conserva la prueba como regresión. Los estándares y estudios transversales están en [los criterios de revisión](.agents/skills/ux-ui-revision/references/criterios.md).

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

El banco inicial tiene 12 casos de marcado y dos candidatas en espera. Se probó la activación local de ambas. Cuando la cola se agota, el flujo espera nuevos casos y detectores. Los 19 perfiles se invocan en Codex para revisar un proyecto. La automatización de GitHub evalúa las reglas de HTML del banco.

### Agregar una mejora

1. Parte de una observación de uso, un fallo reproducible o un cambio publicado por una fuente primaria.
2. Agrega al menos un fallo y un control por cada grupo de casos en `evals/cases.json`. El conjunto de validación debe contemplar un escenario diferente al usado para escribir el detector.
3. Implementa el detector en `scripts/ux_checks.py` y registra su identificador en `candidates`. Ejecuta `python scripts/lab.py propose` y revisa los casos afectados.
4. Integra la candidata y sus casos con revisión normal. El flujo evaluará si procede activar el detector. Para ensayar todo localmente, usa `python scripts/lab.py propose --apply` en una copia o rama de trabajo.

Si el criterio requiere comportamiento real, registra el escenario y el control junto al componente. Usa una prueba de navegador para foco, eventos, movimiento y estados asíncronos. Usa una tarea de usuario cuando quieras comprobar comprensión, tiempo o precisión.

[Agentes de Codex](https://learn.chatgpt.com/docs/agent-configuration/subagents) · [Skills de Codex](https://learn.chatgpt.com/docs/build-skills) · [Programación de GitHub Actions](https://docs.github.com/en/actions/reference/workflows-and-actions/events-that-trigger-workflows#schedule)
