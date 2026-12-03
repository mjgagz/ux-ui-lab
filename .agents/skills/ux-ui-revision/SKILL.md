---
name: ux-ui-revision
description: Audita y mejora componentes y flujos web con criterios verificables de UX/UI. Úsala para revisar interfaces, prototipos o PR, dirigir especialistas de interfaz y convertir fallos reproducibles en pruebas de regresión.
---

# Revisión UX/UI

1. Delimita una tarea real, la ruta, el rol de usuario y el estado inicial. Examina la interfaz y el código disponibles. Captura los resultados iniciales antes de cambiar la implementación.
2. Elige en [especialistas.md](references/especialistas.md) un perfil por componente o problema. Carga [criterios.md](references/criterios.md) si aplica un criterio transversal. Usa un perfil de agente cuando el entorno lo admita y la tarea autorice delegar. Dale la ruta, el componente, la tarea, los estados relevantes y el criterio de cierre.
3. Para cada hallazgo, registra ruta, rol, estado, pasos, resultado observado, consecuencia para la tarea, criterio aplicable y prueba de aceptación. Distingue las comprobaciones ejecutadas de las hipótesis, y los criterios WCAG de las recomendaciones de interacción.
4. Si el usuario pide implementar, reutiliza los componentes y valida al menos el estado corregido y un estado que deba conservarse. Evalúa también el flujo con teclado y en pantallas estrechas cuando la interacción dependa de ellos. Usa datos ficticios para ensayar acciones con consecuencias operativas.
5. Cierra la revisión cuando la evidencia cubra los criterios del encargo o identifique una verificación pendiente. Cuando un hallazgo sea reutilizable, registra el escenario que reproduce el fallo y un control que ya funciona. Si la regla se puede comprobar con HTML renderizado, sigue el flujo de evolución del README. Para foco, movimiento, comportamiento asíncrono o comprensión, usa el tipo de prueba capaz de observar ese resultado.

Entrega primero los hallazgos que dificultan o bloquean la tarea. Si un hallazgo depende de la ejecución, la inspección estática determina dónde buscar y la prueba en navegador confirma el resultado.
