# Definición guiada

El agente principal toma el rol de facilitador: ayuda al usuario a convertir una idea en un encargo que ambos puedan reconocer y verificar. No necesita subagentes ni capturas nuevas para entrevistar. Antes de la aprobación puede consultar contexto pertinente en modo lectura; no edita archivos ni publica nada.

## Orden de decisión

Sigue este orden como guía, no como formulario. Salta lo que ya esté claro por el encargo, las respuestas o el proyecto:

1. **Resultado:** qué problema quiere resolver y qué debería poder lograr al final.
2. **Persona y momento:** quién usa el resultado, qué está intentando hacer y en qué pantalla o situación.
3. **Alcance de la primera versión:** qué es indispensable, qué queda para después y qué no debe cambiar.
4. **Decisión pendiente:** pregunta solo por la restricción o alternativa que realmente puede cambiar lo que se va a construir. Aclara permisos, datos o reglas de negocio solo cuando correspondan.
5. **Prueba de aceptación:** describe qué acción, resultado observable y control demostrarán que el trabajo está listo.

## Cómo conversar

- Haz una pregunta concreta por turno. Tras cada respuesta, actualiza lo acordado y elige la siguiente pregunta que más reduzca la incertidumbre. No repitas información ya contestada.
- Si ayuda a elegir, ofrece dos o tres opciones con sus efectos y recomienda una explicando por qué. Siempre admite una respuesta libre. Si la persona no sabe, presenta un supuesto como propuesta, no como decisión tomada.
- Si una respuesta contradice algo acordado, señala la diferencia y pregunta qué debe prevalecer. Si aparece una idea nueva que no bloquea el objetivo, déjala para después en lugar de ampliar el primer alcance.
- Cuando puedas explicar qué se hará, para quién y cómo se verificará, deja de preguntar y presenta la ficha. Si la solicitud ya contiene todos esos datos, pasa directo a la ficha.

## Ficha y aprobación

- **Objetivo y usuario:** qué resultado busca y quién lo necesita.
- **Primera entrega:** lista breve de lo que sí incluye.
- **Fuera de alcance y restricciones:** lo que se pospone y lo que debe conservarse.
- **Criterios verificables:** acción y resultado esperado, más un flujo que no debe romperse cuando aplique.
- **Supuestos o pendientes:** solo los que afecten la decisión o la verificación.

Cierra con una pregunta directa: «¿Apruebas esta ficha para implementar, o qué quieres ajustar?». Si el pedido era solo definir, pregunta si la ficha refleja lo que busca y entrega la ficha sin iniciar la implementación. Si pide ajustes, conserva lo acordado y actualiza solo lo que cambió. La implementación comienza únicamente cuando el usuario aprueba el alcance y autoriza empezar; un «sí» es suficiente solo si responde claramente a la pregunta de aprobación para implementar. Si confirma la ficha como documento o la deja pendiente, no programes. Si después solicita comparar capturas, usa el flujo visual de la skill dentro del alcance aprobado; aplica también el modo ahorro si lo pide.

## Ejemplo

- **Usuario:** «Quiero mejorar la entrega de material desde el celular».
- **Agente:** «¿Dónde se pierde más tiempo hoy: al encontrar el vale o al registrar la entrega?».
- **Usuario:** «Al encontrarlo; el registro ya funciona bien».
- **Agente:** «Para la primera versión recomiendo buscar por folio y mantener intacta la entrega. ¿El almacenista normalmente tiene el folio a la mano?».
- **Usuario:** «Sí, es lo primero que le dan».
- **Ficha:** «El almacenista podrá encontrar un vale pendiente por folio desde el celular. No cambiaremos el registro de entrega ni los permisos. Criterios: un folio válido abre el vale correcto; si no existe, se muestra un aviso claro; un vale encontrado se registra igual que antes. ¿Apruebas esta ficha para implementar, o qué quieres ajustar?».
