# Criterios de revisión UX/UI

| Perfil | Pregunta | Evidencia y criterio de aceptación |
|---|---|---|
| `ux_teclado` | ¿Se puede terminar la tarea con teclado? | Mide el orden y la visibilidad del foco. Prueba entrada, movimiento, activación, salida y retorno de foco. En pestañas, contrasta flechas y activación con el patrón APG. |
| `ux_decisiones` | ¿Se distingue la próxima acción? | Prueba el tiempo hasta la primera selección y el número de elecciones incorrectas con usuarios. La investigación de Hick ayuda a formular una hipótesis sobre la incertidumbre de elegir. La cantidad de opciones por sí sola es insuficiente para declarar un defecto. |
| `ux_objetivos` | ¿Se puede alcanzar el control con precisión? | Mide el área interactiva real y la separación en CSS px. Verifica WCAG 2.5.8 con sus excepciones. Si la tarea genera errores, contrasta el número de toques fallidos y el tiempo en el dispositivo. |
| `ux_recuperacion` | ¿Se entiende qué pasó y cómo continuar tras un fallo? | Induce un fallo en un entorno de prueba. Comprueba que el estado, el mensaje y la acción para recuperarse se conservan y se pueden percibir al reenfocar o usar tecnología de asistencia. |

WCAG 2.2 identifica requisitos comprobables. APG describe patrones de implementación. Fitts y Hick son resultados experimentales que ayudan a plantear hipótesis sobre las interfaces. Una revisión de código o una captura orientan la investigación. Para medir tiempos, errores o frecuencia de uso hacen falta observaciones de tareas.

- [WCAG 2.2, W3C](https://www.w3.org/TR/WCAG22/)
- [Patrón de pestañas, WAI-ARIA APG](https://www.w3.org/WAI/ARIA/apg/patterns/tabs/)
- [Patrón de opciones excluyentes, WAI-ARIA APG](https://www.w3.org/WAI/ARIA/apg/patterns/radio/)
- [Fitts, 1954](https://doi.org/10.1037/h0055392)
- [Hick, 1952](https://doi.org/10.1080/17470215208416600)
