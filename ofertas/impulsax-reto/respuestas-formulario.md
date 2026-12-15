# Impulsax · FDE de licitaciones: respuestas del formulario

Formulario: https://impulsax.es/trabaja-con-nosotros/fde-licitaciones/?origen=linkedin
Plazo: **sábado 5/12/2026 a las 23:59** (mejor enviarlo el viernes 4).
Puesto: 100 % remoto en España, 18.000–22.000 € brutos/año más variable.

> ⚠️ Lo que lleva **[REVISA]** tienes que confirmarlo tú antes de enviar.

## 1. Sobre ti
- **Nombre y apellidos:** Samuel Fuentes Pazos
- **Email:** samufuentesp@gmail.com
- **Teléfono:** +34 673 979 119
- **Ciudad y país:** Santiago de Compostela, España
- **LinkedIn / GitHub:** https://github.com/NotSaam (y https://www.linkedin.com/in/notsaam)
- **Nivel de estudios más alto [REVISA]:**
  - Si tienes el título del CFGS DAW: «FP superior en informática (DAW, DAM, ASIR)».
  - Si no lo terminaste: «Otra FP» con el CFGM de Sistemas Microinformáticos y Redes.
  - Piden experiencia acreditable para los pliegos, así que aquí no se puede exagerar.
- **Nombre exacto del título [REVISA]:** «Técnico Superior en Desarrollo de Aplicaciones Web» o «Técnico en Sistemas Microinformáticos y Redes».
- **Centro:** IES Maximino Romero de Lema

### Experiencia [REVISA, tiene que cuadrar con tu vida laboral]
- **Experiencia total:** propuesta de **2 años y 11 meses**.
  - Servicio Móvil, may 2022 – sep 2024: 2 años y 4 meses.
  - Concello de Ponteceso, jun – sep 2021: unos 4 meses.
  - KAIR0S como autónomo, desde jun 2026: unos 6 meses.
- **Acreditable con vida laboral o certificados:** solo lo que aparezca de alta en tu vida laboral. Si Servicio Móvil fue con contrato, son al menos 2 años y 4 meses.
- **Puestos:**
  - Desarrollador de aplicaciones web en Servicio Móvil (2022–2024).
  - Técnico informático en el Concello de Ponteceso (2021).
  - Desarrollador full-stack autónomo de KAIR0S, un SaaS para clubes de fútbol (2026–actualidad).
- **Permiso de trabajo:** Sí
- **¿Cuándo podrías empezar?:** Inmediatamente
- **Pretensión salarial:** 18.000 € brutos/año, el mínimo de la banda publicada (18–22k).
- **CV:** CV-Samuel-Fuentes.pdf

## 2. Licitaciones, IA y scraping
- **¿Te encaja que crezca hacia scraping, automatización y SaaS?** «Sí, me motiva más construir sistemas y automatizaciones».
- **¿Experiencia en licitaciones públicas?** «No, pero me manejo bien investigando, leyendo documentación y automatizando cosas nuevas». Es honesto: tu contacto con licitaciones es la de Tragsa como candidato, no tramitándolas.
- **¿Qué herramientas de IA y automatización usas y cómo las integras?**

  > Uso Claude Code a diario como entorno principal de desarrollo: le doy contexto del repo con un CLAUDE.md, le pido planes antes de tocar código y reviso cada diff. Para tareas largas lanzo subagentes en paralelo (uno busca, otro implementa, otro revisa) y tengo tareas programadas que corren solas cada día. Por ejemplo, un flujo que revisa portales de empleo, filtra ofertas y lleva un registro en Markdown. He construido SYNERG0S, un sistema de tres agentes (orquestador, desarrollo y testing) que se coordinan con tests de regresión, y mcp-sql-guard, un servidor MCP para que un LLM consulte una base de datos SQL con control de acceso y registro de auditoría. También he montado RAG con FastAPI y Next.js (PHAR0S). Para automatizar uso scripts de Python o Node antes que herramientas no-code; el código queda versionado y es más fácil de depurar.

- **¿Experiencia con scraping y parseo de documentos?** «Sí, he hecho scripts de scraping o automatizaciones básicas (Python/Node, BeautifulSoup, APIs, n8n/Make)». Es el nivel honesto. En el reto se ve que sabes ir a los feeds ATOM oficiales y extraer texto de PDF.
- **Bloqueo por robots.txt y la IA se niega:**

  > Primero busco si los datos existen por una vía oficial. En contratación pública casi siempre la hay: la Plataforma de Contratación publica sus datos abiertos como feeds ATOM (CODICE) y volcados mensuales en ZIP, y muchas plataformas autonómicas se agregan ahí o tienen su propia API o datos abiertos. Eso es más estable que raspar HTML y no se salta nada. Si no hay alternativa, leo los términos de uso: robots.txt no es una barrera técnica, pero indica lo que el sitio permite, y me lo tomo en serio. Para datos públicos se puede pedir acceso o una exportación al organismo, o usar el servicio de suscripción y alertas que ofrecen. Si el uso es legítimo y está permitido, ajusto el enfoque: pocas peticiones, identificadas, con caché y sin forzar bloqueos ni captchas. Si la IA se niega, no intento engañarla: le explico el contexto (datos públicos, licencia, volumen) y le pido que me ayude con la vía oficial. Normalmente esa vía es la buena.

## 3. El reto
- **Resultado:** `resultado-reto-licitaciones-2026-11-24.md`, en esta carpeta.
- **Vídeo (2–4 min):** `video/reto-impulsax-voz.mp4` (3:56, voz edge-tts es-ES-AlvaroNeural, la misma del vídeo de SYNERG0S en LinkedIn). Samuel lo sube y pasa el enlace.
- **Conversación con la IA:** `conversacion-ia.md`.
- **¿Cómo lo dejarías funcionando solo cada día y cómo meterías las plataformas autonómicas?** Ver la sección «Automatización» de `resultado-reto-licitaciones-2026-11-24.md`; el resumen para el campo está abajo.

  > Lo dejaría como una tarea programada diaria (cron o GitHub Actions a primera hora). (1) Descarga incremental de los feeds ATOM de la PLACSP y del feed de plataformas agregadas (Cataluña, Madrid, País Vasco, Andalucía, Galicia, Navarra, La Rioja…), siguiendo los enlaces «next» hasta la última fecha procesada y guardando el estado en una base de datos (Postgres o SQLite) con el expediente como clave. (2) Filtro por CPV (72*, 48*), palabras clave y presupuesto, más una clasificación con LLM para los dudosos. (3) Descarga de PCAP y PPT, extracción de texto (pdftotext y OCR si hace falta) y extracción estructurada con LLM de objeto, importes, duración y prórrogas, baremo con fórmula del precio y baja temeraria, solvencia y plazo, siempre con la cita literal del pliego para poder verificarla. (4) Aviso diario por correo o Slack con las que encajan y un panel con estado y plazos. Para las plataformas autonómicas que no se agregan, un conector por plataforma (API o datos abiertos donde exista) detrás de la misma interfaz. Convertirlo en SaaS sería multiusuario: perfiles de empresa con sus CPV, solvencia y presupuesto, puntuación de encaje por licitación y alertas.

## 4. Envío
- Marcar «He leído la información sobre protección de datos».
- «Podéis conservar mis datos para futuras ofertas»: sí.
