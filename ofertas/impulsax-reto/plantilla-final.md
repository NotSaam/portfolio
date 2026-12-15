## Límites y cosas a tener en cuenta
- **Fecha y hora de cierre:** muchos pliegos no la fijan y remiten al anuncio. En esos casos uso la del anuncio oficial (feed) y lo indico en la ficha.
- **Fórmulas en imagen:** algunas fórmulas del precio venían como imagen dentro del PDF. Cuando no se ha podido leer con fiabilidad, la ficha lo dice. En producción haría falta OCR o un modelo con visión sobre la página concreta.
- **Galicia (AMTEGA):** los pliegos de Contratos Públicos de Galicia solo se descargan tras un reCAPTCHA. No lo he automatizado; esa ficha lleva los datos oficiales de la página y queda pendiente de completar con el PCAP.
- **Contratos menores:** quedan fuera; el feed usado es el «sin menores» y la PLACSP de licitaciones.
- **Cortafuegos de la PLACSP:** bloquea la IP si se lanzan muchas peticiones en paralelo, y me pasó durante el reto. Hay que descargar de forma secuencial, con pausas y reintentos, o tirar del volcado mensual en ZIP.

## Cómo lo dejaría funcionando solo cada día (y como SaaS)
1. **Ingesta incremental diaria** (cron o GitHub Actions a las 7:00):
   - Recorrer los feeds de la PLACSP y de plataformas agregadas siguiendo los enlaces `next` hasta la última fecha ya procesada.
   - Guardar cada expediente en Postgres por su `id` de entrada, con su historial de estados (PUB → EV → ADJ…) y de publicaciones.
2. **Filtro en dos pasos:**
   - Reglas baratas: CPV, presupuesto, NUTS, tipo de procedimiento.
   - Clasificación con LLM solo de los dudosos, con el título y el objeto del PPT.
3. **Extracción de pliegos:**
   - Descarga de PCAP y PPT y extracción de texto (OCR si es escaneado).
   - Extracción estructurada con LLM contra un esquema JSON fijo: importes, duración, prórrogas, baremo, fórmula, baja temeraria, solvencia, garantías, cierre y medio de presentación.
   - Cada campo con la cita literal y la página, y validaciones automáticas: que los puntos sumen 100, que el IVA cuadre, fecha de cierre posterior a la de publicación…
4. **Salida:**
   - Correo o Slack diario con las nuevas que encajan, ordenadas por puntuación de encaje y plazo.
   - Panel con el embudo detectada → analizada → presentada → adjudicada, y alertas de plazo.
5. **Autonómicas no agregadas:** un conector por plataforma (API o datos abiertos donde existan) detrás de la misma interfaz, con su propio estado incremental y monitor de errores.
6. **Como SaaS:**
   - Multiempresa: cada cliente define sus CPV, territorio, presupuesto y solvencia acreditable.
   - El sistema puntúa el encaje de cada licitación y prepara el borrador de documentación (DEUC, declaración responsable, memoria técnica a partir de plantillas).
   - El feedback de qué se presentó y qué se ganó sirve para afinar el filtro.
