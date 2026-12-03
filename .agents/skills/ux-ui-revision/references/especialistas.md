# Especialistas de interfaz

| Área | Perfil | Primera comprobación |
|---|---|---|
| Header | `ui_header` | El encabezado identifica la vista y deja visible el foco al desplazarse. |
| Navbar | `ui_navbar` | La ubicación activa y el destino se entienden al navegar, recargar y volver atrás. |
| Main | `ui_main` | El enlace de salto llega al contenido y su orden permite comenzar la tarea. |
| Sidebar y drawer | `ui_sidebar_drawer` | El panel abre y cierra con el foco esperado, también al cambiar el ancho. |
| Footer | `ui_footer` | Los enlaces de soporte y destinos secundarios siguen accesibles en móvil y con teclado. |
| Hero | `ui_hero` | En pantalla estrecha se entiende la propuesta y se alcanza la acción principal. |
| Card | `ui_card` | Con un título largo, las acciones principal y secundarias siguen siendo identificables y operables. |
| Tablas y listas | `ui_tablas_listas` | Se encuentra un registro y se conserva su contexto al filtrar, ordenar o paginar. |
| Gráficas y KPIs | `ui_graficas_kpis` | Un valor publicado se puede conciliar con su fuente, periodo, unidad y filtro. |
| Button y link | `ui_button_link` | El nombre, el elemento y el comportamiento corresponden a la acción o al destino. |
| Formularios e inputs | `ui_formularios_inputs` | Se corrige un error y se envía el formulario con los demás valores conservados. |
| Modal, toast y tooltip | `ui_modal_toast_tooltip` | El mensaje es perceptible y la persona conserva una posición de foco predecible. |
| Sistema de diseño y tokens | `ui_sistema_tokens` | Color, tipografía, espaciado, radios, elevación y superficies siguen reglas coherentes en claro y oscuro. |
| Animaciones y transiciones | `ui_movimiento` | Un cambio de estado comunica el mismo resultado con movimiento normal y reducido. |
| Arquitectura y datos | `ui_arquitectura_datos` | Se puede rastrear el dato desde su fuente hasta el estado visible y reproducir un fallo o dato desactualizado. |

## Cómo dirigir una revisión

Usa el área donde se origina el problema para escoger el perfil principal. Por ejemplo, un encabezado fijo que tapa un campo enfocado corresponde a `ui_header`, una ubicación activa incorrecta corresponde a `ui_navbar`, y un panel móvil que pierde el foco al cerrar corresponde a `ui_sidebar_drawer`. Un KPI con etiqueta ambigua corresponde a `ui_graficas_kpis`. Si el valor llega incorrecto desde una consulta, pasa la muestra a `ui_arquitectura_datos`.

Activa un perfil transversal de [criterios de revisión](criterios.md) cuando el componente necesite comprobar teclado, toma de decisiones, precisión de interacción o recuperación. Por ejemplo, un estilo de foco recortado en las pestañas de CN012 se puede documentar con `ui_navbar` y `ux_teclado`, usando la misma secuencia de teclado.

Acota cada encargo a una ruta, un componente, un escenario y una pregunta. Pide una observación reproducible, la prueba de aceptación y el estado de control que debe seguir pasando. Antes de repetir una ronda, revisa si queda un criterio incumplido o si la evidencia requiere una prueba humana. Registra el caso cuando pueda volver a ejercitarse en una interfaz futura.

## Fuentes de los criterios

- [WCAG 2.2](https://www.w3.org/TR/WCAG22/) y [regiones de página en APG](https://www.w3.org/WAI/ARIA/apg/patterns/landmarks/).
- [Patrones de interacción APG](https://www.w3.org/WAI/ARIA/apg/patterns/) para navegación, cuadros de diálogo y controles.
- Tutoriales WAI de [tablas](https://www.w3.org/WAI/tutorials/tables/), [formularios](https://www.w3.org/WAI/tutorials/forms/) e [imágenes complejas](https://www.w3.org/WAI/tutorials/images/complex/).
- [Formato del Design Tokens Community Group](https://www.w3.org/community/reports/design-tokens/CG-FINAL-format-20251028/) para valores, grupos, tipos y referencias de tokens.
- [Preferencia de movimiento reducido en Media Queries](https://www.w3.org/TR/mediaqueries-5/#prefers-reduced-motion).
