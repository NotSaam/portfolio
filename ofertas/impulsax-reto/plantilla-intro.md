# Licitaciones del 24/11/2026: desarrollo web, software e IA por debajo de 70.000 €

**Candidato:** Samuel Fuentes Pazos · Reto del proceso FDE de licitaciones de Impulsax
**Resultado:** {{N}} licitaciones publicadas el 24/11/2026 en España que encajan.

## Cómo lo he hecho (resumen)
1. **Fuente: datos abiertos oficiales, no scraping del buscador.**
   - Feed ATOM/CODICE de la Plataforma de Contratación del Sector Público (PLACSP): volcado de noviembre, 122 ficheros y unos 1,8 GB descomprimido.
   - Feed de **plataformas agregadas** (sin contratos menores): Cataluña, Euskadi, Galicia, Andalucía, Madrid…
   - Total analizado: ~30.300 expedientes distintos con actividad en noviembre.
2. **Fecha:** cuenta como «publicada el 24/11» la que tiene la **primera** publicación de su anuncio de licitación (`DOC_CN`) ese día.
   - Euskadi republica el mismo anuncio con cada corrección, así que filtrar por «cualquier publicación ese día» mete expedientes de semanas antes.
   - Sin ese ajuste salían 35 candidatas; con él, 17.
   - Ese día se publicaron unas 414 licitaciones en la PLACSP y unas 433 en plataformas autonómicas.
3. **Tema:**
   - CPV 72* (servicios TI) o 48* (software), en el expediente o en sus lotes.
   - O palabras clave en el título: web, portal, software, aplicación, plataforma, IA, chatbot, SaaS, licencias, digitalización…
   - Después, revisión manual de cada caso. Fuera quedaron, por ejemplo, alquiler de plataformas elevadoras, licencias de uso de casetas y megafonía.
   - También pasé un filtro amplio (informática, digital, sistema, electrónica…) sobre las ~850 del día para no dejarme nada sin CPV de TI. No añadió ninguna relevante.
4. **Importe:**
   - Presupuesto base de licitación **sin IVA < 70.000 €**.
   - El valor estimado (con prórrogas y modificaciones) y el importe con IVA van en cada ficha. Hay casos como el Institut de Cultura de Barcelona: 57.954 € de PBL anual, pero 278.178 € de valor estimado.
5. **Pliegos:**
   - Descarga de PCAP y PPT desde los enlaces del propio feed y extracción de texto con `pdftotext`.
   - Lectura en paralelo con subagentes de Claude Code y una plantilla fija: qué piden, cuánto pagan, baremo con fórmula y baja temeraria, y cierre.
   - Regla: «si no está en el pliego, se dice; no se inventa». Cada ficha cita la cláusula de origen para poder verificarla.

Código: `fetch_feed.py` (descarga del feed), `parse_feed.py` (parseo y filtro), `get_pliegos.py` (pliegos y texto) y `montar_resultado.py` (este documento).
