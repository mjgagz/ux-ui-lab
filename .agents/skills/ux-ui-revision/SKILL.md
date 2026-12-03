---
name: ux-ui-revision
description: Audita y mejora flujos web con criterios verificables de accesibilidad, toma de decisiones, precisión de interacción y prevención de errores. Úsala para revisar interfaces, prototipos o PR de UX/UI y convertir fallos reproducibles en pruebas de regresión.
---

# Revisión UX/UI

1. Delimita una tarea real, la ruta, el rol de usuario y el estado inicial. Examina la interfaz y el código disponibles. Captura los resultados iniciales antes de cambiar la implementación.
2. Consulta en [criterios.md](references/criterios.md) los criterios pertinentes. Comprueba si el entorno admite perfiles de agente. Usa solo los especialistas aplicables cuando la tarea autorice delegar. Cada perfil aporta evidencia sobre su criterio y el revisor principal combina los hallazgos por tarea e impacto.
3. Para cada hallazgo, registra ruta, rol, estado, pasos, resultado observado, consecuencia para la tarea, criterio aplicable y prueba de aceptación. Distingue las comprobaciones ejecutadas de las hipótesis, y los criterios WCAG de las recomendaciones de interacción.
4. Si el usuario pide implementar, reutiliza los componentes y valida al menos el estado corregido y un estado que deba conservarse. Evalúa también el flujo con teclado y en pantallas estrechas cuando la interacción dependa de ellos. Usa datos ficticios para ensayar acciones con consecuencias operativas.
5. Cuando un hallazgo aporte un caso reutilizable, agrega un caso positivo y un control negativo a la evaluación correspondiente. Para reglas nuevas, sigue la sección de evolución del README del repositorio. Justifica el impacto con los resultados por caso.

Entrega primero los hallazgos que dificultan o bloquean la tarea. Si un hallazgo depende de la ejecución, la inspección estática determina dónde buscar y la prueba en navegador confirma el resultado.
