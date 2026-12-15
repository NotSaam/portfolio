# Conversación con la IA (Claude Code): prompts y pasos del reto

Herramienta: Claude Code (agente en terminal) con subagentes en paralelo. Es un resumen fiel y ordenado de los prompts y las decisiones. La sesión completa tenía además datos personales y otras tareas, así que no la exporto tal cual.

## 1. Planteamiento
> Prompt: «Saca todas las licitaciones publicadas el 24/11/2026 en España de desarrollo web, software e IA por debajo de 70.000 €. Para cada una: expediente, órgano, título, enlace y, de los pliegos, qué piden, cuánto pagan, el baremo (con la fórmula del precio y la baja temeraria) y el cierre. Usa fuentes oficiales.»

Decisión: no raspar el buscador web de la PLACSP. Usar sus **datos abiertos** (sindicación ATOM/CODICE):
- `sindicacion_643`: licitaciones de la PLACSP.
- `sindicacion_1044`: plataformas autonómicas agregadas, sin menores.

## 2. Descarga
> «Escribe un script que recorra el feed ATOM hacia atrás siguiendo los enlaces rel="next" hasta pasar el 23/11 y guarde cada página.» → `fetch_feed.py`

- Las autonómicas salieron rápido del ZIP mensual.
- En la PLACSP lancé descargas en paralelo para acelerar y el WAF bloqueó la IP: devolvía «Request Rejected».
- > «Haz la descarga secuencial, con pausa entre páginas y reintentos con espera si llega la página de bloqueo.»
- Al final tiré del volcado mensual en ZIP: 122 ficheros, 1,8 GB descomprimido.

## 3. Parseo y filtro
> «Parsea las entradas (CODICE): expediente, órgano, título, CPV del expediente y de los lotes, presupuesto sin y con IVA, valor estimado, duración, fin de plazo, publicaciones (NoticeTypeCode + IssueDate) y enlaces a PCAP/PPT. Deduplica por id de entrada quedándote con la versión más reciente.» → `parse_feed.py`

- Primera pasada: 35 candidatas. Revisándolas vi expedientes de Euskadi publicados el 2 o el 10 de noviembre que aparecían porque se **republicaron** el 24 por una corrección.
- > «Cuenta como publicada el 24/11 solo si la primera publicación DOC_CN es de ese día.» → 17 candidatas autonómicas.
- Después, con el volcado de la PLACSP: +9 estatales.
- > «Pasa un filtro amplio (informática, digital, sistema, electrónica…) sobre todas las del 24/11 por debajo de 70k que no hayan entrado, para ver si se me escapa algo sin CPV de TI.» No apareció nada relevante.
- Revisión manual de falsos positivos: plataformas elevadoras, licencias de uso de casetas, megafonía, alquiler de iluminación.

## 4. Pliegos
> «Descarga PCAP y PPT de cada candidata con los enlaces del feed y extrae el texto con pdftotext -layout.» → `get_pliegos.py`

Instrucción común para los subagentes (`data/BRIEF-fichas.md`), resumida:
> «Por cada licitación, saca de los pliegos: qué piden (3-4 líneas), cuánto pagan (PBL sin y con IVA, valor estimado y qué incluye, duración, prórrogas, forma de pago, lotes), baremo en tabla (criterio | puntos | cómo se calcula) con la fórmula del precio y el criterio exacto de baja temeraria, y cierre (fecha y hora y dónde se presenta). Si un dato no está en el pliego, escribe "No consta en el pliego"; no lo deduzcas. Cita la cláusula de origen. Los pliegos en catalán o euskera se resumen en castellano.»

Cinco subagentes en paralelo, de dos a cuatro licitaciones cada uno.

Incidencias que resolvieron o marcaron:
- Fórmulas del precio que en el PDF eran imágenes: una se leyó del PDF y otra queda marcada como no legible.
- Pliegos que no fijan la hora de cierre y remiten al anuncio.
- Erratas: un número de expediente distinto en el PPT, un año 2025 por 2027, un céntimo de diferencia entre cuadros.

Galicia (AMTEGA): los pliegos están detrás de un reCAPTCHA. No lo automatizo; la ficha queda con los datos oficiales de la página.

## 5. Montaje
> «Monta un Markdown con la tabla resumen y las fichas, una sección de casos frontera y otra de cómo lo dejarías funcionando cada día.» → `montar_resultado.py` → `resultado-reto-licitaciones-2026-11-24.md`
