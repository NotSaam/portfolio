# Licitaciones del 24/11/2026: desarrollo web, software e IA por debajo de 70.000 €

**Candidato:** Samuel Fuentes Pazos · Reto del proceso FDE de licitaciones de Impulsax
**Resultado:** 15 licitaciones publicadas el 24/11/2026 en España que encajan.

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

## Resumen

| # | Expediente | Órgano | Título | Tipo | PBL sin IVA | Fin de plazo | Plataforma | Enlace |
|---|---|---|---|---|---|---|---|---|
| 1 | CONMIX-0310/2026 | Ajuntament de Reus | L’objecte del contracte és el subministrament d’un sistema de digitalització i classificació automàtica de doc… | IA / desarrollo | 28.181,76 € | 2026-12-09 23:59 | PSCP Cataluña | [anuncio](https://contractaciopublica.cat/ca/detall-publicacio/d1a0b606-81fb-462d-b1c7-4766eb3b33f6/300948441) |
| 2 | 006_26001719 | Institut de Cultura de Barcelona | Les prestacions consisteixen en el servei d’oficina tècnica especialitzada per donar suport a la planificació,… | Web | 57.953,80 € | 2026-12-28 12:00 | PSCP Cataluña | [anuncio](https://contractaciopublica.cat/ca/detall-publicacio/11d02b68-ffda-455e-9986-2ff66b62ef0f/300946888) |
| 3 | PR-2027-50 | Departament de la Presidència | Servei de prestació de treballs tècnics de gestió documental especialitzat per anonimitzar dades personals i/o… | IA / datos | 14.235,80 € | 2026-12-09 14:00 | PSCP Cataluña | [anuncio](https://contractaciopublica.cat/ca/detall-publicacio/c95c7518-40bc-4aed-bf2d-e391ddb591e5/300948211) |
| 4 | 300/2026/00590 | Área de Gobierno de Cultura, Turismo y Deporte | Contrato de suministro de una plataforma para la gestión de clubs de lectura virtuales y las licencias de eboo… | Plataforma web | 28.820,96 € | 2026-12-11 23:59 | PLACSP | [anuncio](https://contrataciondelestado.es/wps/poc?uri=deeplink:detalle_licitacion&idEvl=8B%2BBQLiuBxw3vLk2DU2Ddg%3D%3D) |
| 5 | 2026-065 | Gerencia Calviá 2000 | Contrato mixto de suministro en modalidad SAAS de la aplicación de gestión de recursos humanos y nóminas A3NNU… | SaaS | 60.450,00 € | 2026-12-09 23:59 | PLACSP | [anuncio](https://contrataciondelestado.es/wps/poc?uri=deeplink:detalle_licitacion&idEvl=OBl0NRQx0YEmMOlAXxDEjw%3D%3D) |
| 6 | 8004330008-2026-0011604 | Diputació de Tarragona | L’objecte d’aquest contracte és el subministrament de la plataforma GLPI en modalitat SaaS (Software as a Serv… | SaaS | 57.600,00 € | 2026-12-02 14:00 | PSCP Cataluña | [anuncio](https://contractaciopublica.cat/ca/detall-publicacio/eed8f7af-3fd6-4bdd-b7a7-de98a64f5c05/300948818) |
| 7 | 2026000129/SERV/HAC | Concejalía Delegada de Modernización Administrativa y Digita | Servicio de mantenimiento del sistema de control de presencia y de las tabletas de firma electrónica biométric… | Mantenimiento de software | 25.200,00 € | 2026-12-10 23:59 | PLACSP | [anuncio](https://contrataciondelestado.es/wps/poc?uri=deeplink:detalle_licitacion&idEvl=O9%2BDVW%2BvRuY4NavIWzMcHA%3D%3D) |
| 8 | 962/2026 | Parlamento Vasco-Mesa del Parlamento Vasco | Servicios de mantenimiento de equipos y aplicaciones informáticas… | Mantenimiento de software | 45.700,00 € | 2026-12-10 14:00 | Euskadi | [anuncio](https://www.contratacion.euskadi.eus/webkpe00-kpeperfi/es/contenidos/anuncio_contratacion/expjaso766292/es_doc/index.html) |
| 9 | 310/26 | Junta de Gobierno del Ayuntamiento de Santander | Suministro de Licencias DocuWare y bolsa de horas para actuaciones técnicas de la plataforma.… | Licencias + soporte | 23.170,00 € | 2026-12-10 23:59 | PLACSP | [anuncio](https://contrataciondelestado.es/wps/poc?uri=deeplink:detalle_licitacion&idEvl=3eYPthX%2B0J4ZDGvgaZEVxQ%3D%3D) |
| 10 | 2026/CO_SSUM/0046 | Ayuntamiento de Vitoria-Gasteiz-Concejala Delegada del Depar | Renovación soporte y mantenimiento de 10 licencias perpetuas CA-PLEX… | Licencias + soporte | 44.628,09 € | 2026-12-16 14:00 | Euskadi | [anuncio](https://www.contratacion.euskadi.eus/webkpe00-kpeperfi/es/contenidos/anuncio_contratacion/expjaso766529/es_doc/index.html) |
| 11 | PcPG/2026/829652 | Axencia para a Modernización Tecnolóxica de Galicia (AMTEGA) | AMT-2027-0009: Contratación del suministro de las suscripciones del software comercial para la textualización… | Licencias (IA de voz) | 24.000,00 € | 2026-12-11 14:00 | Galicia | [anuncio](https://www.contratosdegalicia.gal/licitacion?N=829652) |
| 12 | 26/ANT/59252 | Rectorado de la Universidad de Sevilla | Suministro final de la licencia Signals ChemDraw University Edition Medium 151 a 300 usuarios con cobertura de… | Licencias | 21.098,00 € | 2026-12-10 18:00 | PLACSP | [anuncio](https://contrataciondelestado.es/wps/poc?uri=deeplink:detalle_licitacion&idEvl=QbMA4HVOSVV9PLkba5eRog%3D%3D) |
| 13 | 2026CONTRA000112 | Teniente de Alcalde de Contratación del Ayuntamiento de Ante | La  adquisición de tres licencias de Autodesk Architecture, Engineering and Construcction Collection, para el… | Licencias | 33.600,00 € | 2026-12-09 23:59 | PLACSP | [anuncio](https://contrataciondelestado.es/wps/poc?uri=deeplink:detalle_licitacion&idEvl=Qyvu%2BZ7rojcaF6cS8TCh%2FA%3D%3D) |
| 14 | 914787/26 | Àrea Metropolitana de Barcelona | Contracte administratiu de subministrament consistent en la subscripció de llicencies del programari BIMcollab… | Licencias | 32.793,00 € | 2026-12-09 14:00 | PSCP Cataluña | [anuncio](https://contractaciopublica.cat/ca/detall-publicacio/570d7a9a-2ec6-4a26-89d0-4990beadccff/300948704) |
| 15 | 2611MS04 | Corporació Catalana de Mitjans Audiovisuals, SA (CCMA, SA) | Renovar per un any més la subscripció de les llicències de RedHat actuals. * 17 Red Hat Enterprise Linux Serve… | Licencias | 22.000,00 € | 2026-12-09 13:00 | PSCP Cataluña | [anuncio](https://contractaciopublica.cat/ca/detall-publicacio/4f2c6e23-791f-4bcb-abf9-fda32fbc0089/300947898) |

## Fichas (datos sacados de los pliegos)

### 1. Digitalización con IA del archivo de RRHH y chatbot laboral (Reus)
- **Expediente:** CONMIX-0310/2026
- **Órgano de contratación:** Ajuntament de Reus (unidad de seguimiento: Servei de Tecnologies de la Informació i Telecomunicacions)
- **Título oficial:** «Subministrament d'un sistema de digitalització i classificació automàtica de documents de l'arxiu en paper de RRHH i d'un xatbot per l'espai laboral» (literal, en catalán)
- **Enlace:** https://contractaciopublica.cat/ca/detall-publicacio/d1a0b606-81fb-462d-b1c7-4766eb3b33f6/300948441
- **Tipo / procedimiento:** Contrato mixto de suministros y servicios (art. 18 LCSP), adjudicado con el régimen de suministros. CPV 48983000-2, 72420000-0, 72200000-7, 72212220-7. Tramitación ordinaria; procedimiento abierto simplificado sumario (art. 159.6 LCSP).

**Qué piden.** (1) Suministrar en la nube un sistema con IA que ingiera, clasifique automáticamente por páginas, separe en expedientes, permita validar, firme con sello de órgano y archive los documentos en papel del archivo de RRHH (estimación: 3.500 expedientes, 120.000 hojas; el escaneo lo hace el Ayuntamiento), y mantenerlo con soporte técnico y coste de procesado IA durante 1 año, con plan de retorno y borrado final de datos. (2) Suministrar un asistente virtual/chatbot con IA generativa instalado on premise en el espacio laboral de la intranet (portal del empleado epsilon RH) para consultas sobre normativa, instrucciones y convenio, respondiendo solo con documentación oficial y citando fuentes. Implantación de ambos sistemas en máximo 6 meses; exige ENS categoría media, datos en la UE y equipo mínimo (jefe de proyecto, consultor IA, programador sénior web).

**Cuánto pagan.**
- Presupuesto base de licitación sin IVA: 28.181,76 € · con IVA: 34.099,93 € (IVA 21 %). Desglose con IVA: 22.746,19 € sistema de digitalización, 4.549,24 € chatbot (27.295,42 € los 6 primeros meses de suministro) y 6.804,51 € por el año de soporte, mantenimiento y nube. Máximos sin IVA: 18.798,50 € / 3.759,70 € / 5.623,56 €.
- Valor estimado: 33.818,11 € sin IVA (28.181,76 € de duración inicial + 5.636,35 € de posibles modificaciones del 20 %; sin prórrogas).
- Duración: 1 año y 6 meses desde el día siguiente a la formalización (aceptación de la adjudicación): 6 meses de suministro + 1 año de soporte y mantenimiento en la nube · Prórrogas: no previstas (el apartado D no las contempla).
- Forma de pago: cada sistema se factura tras el acta de recepción; el soporte y mantenimiento en la nube, trimestralmente por servicios prestados (PPT 18). Factura electrónica (formato Facturae, firma reconocida), con n.º de expediente y NIO; plazos del art. 198 LCSP (30 días para aprobar y 30 para pagar). Gasto plurianual 2027-2028.
- Lotes: no (justificado en el apartado A).

**Baremo.**
| Criterio | Puntos | Cómo se calcula |
|---|---|---|
| Precio del sistema de digitalización y clasificación del archivo de RRHH (máx. 18.798,50 € sin IVA) | 67 | Fórmula de precio (abajo) |
| Precio del asistente virtual / chatbot del espacio laboral (máx. 3.759,70 € sin IVA) | 13 | Fórmula de precio (abajo) |
| Precio del soporte, mantenimiento y servicio en la nube (máx. 5.623,56 € sin IVA) | 20 | Fórmula de precio (abajo) |
| **Total** | 100 | Todos automáticos |

- **Fórmula del precio:** Pi = Pmax × (IMax − Ov) / (IMax − Om), donde Pmax = puntuación máxima del criterio, Pi = puntuación del licitador, Om = importe más bajo ofertado (IVA excluido), Ov = importe del licitador que se valora (IVA excluido), IMax = importe máximo de licitación (IVA excluido). Se redondea a dos decimales; una oferta sin baja obtiene 0 puntos.
- **Baja temeraria / oferta anormalmente baja:** sobre el precio global (suma de los tres precios). 1 licitador: inferior al presupuesto base en más de 25 unidades porcentuales. 2 licitadores: inferior en más de 20 unidades porcentuales a la otra. 3 licitadores: inferior en más de 10 unidades porcentuales a la media aritmética (excluyendo de la media la oferta más alta si la supera en más de 10 unidades). 4 o más: inferior en más de 10 unidades porcentuales a la media; si hay ofertas más de 10 unidades por encima de la media, se recalcula sin ellas (mínimo sobre las 3 más bajas). Se tramita según la ley (art. 149 LCSP).

**Cierre.** El pliego no da fecha concreta: «10 dies hàbils a comptar des de l'endemà de la publicació de l'anunci» en el perfil del contratante (si el último día es inhábil, se pasa al siguiente hábil), sin hora. El feed indica el 9/12/2026 a las 23:59, que cuadra con 10 días hábiles desde el 25/11/2026 (contando el 8/12 como festivo); prevalece la fecha del anuncio, a la que remite el pliego. Presentación en un único sobre electrónico mediante la herramienta «presentació telemàtica d'ofertes» (guía de uso del AOC, servicio eLicita) accesible desde la Plataforma de Serveis de Contractació Pública de la Generalitat (perfil del Ajuntament de Reus) o desde www.reus.cat.

**Fuentes:** PCAP Quadre de característiques apartados A, B2, B3, C, D, F, G3, H, I, L, N, Q, R y U; PCAP cláusulas 4.ª, 11.2 y 27; PPT apartados 2, 3, 4, 5 y 18.
**Notas:** Solo criterios automáticos de precio (tres subcriterios); el apartado G3 dice que «es valorarà els mitjans personals» pero no hay criterio que los puntúe. La cláusula 4.ª dice que el contrato puede prorrogarse según el apartado D, pero el apartado D no prevé prórrogas. Exclusión si la memoria técnica no sigue el guion obligatorio o no acredita todos los requisitos del PPT. Sin garantía provisional ni definitiva; sin revisión de precios. El desglose con IVA tiene un redondeo de 0,01 € (22.746,19 + 4.549,24 = 27.295,43 frente a los 27.295,42 indicados).

---

### 2. Oficina técnica de proyectos web y soluciones digitales (ICUB)
- **Expediente:** 006_26001719
- **Órgano de contratación:** Institut de Cultura de Barcelona (ICUB), Gerencia, por delegación de la Presidencia del ICUB
- **Título oficial:** «Servei d'oficina tècnica especialitzada en la planificació, coordinació i seguiment de projectes web, aplicacions i altres serveis digitals adreçats a la ciutadania, i suport a la definició de solucions tecnològiques en l'àmbit digital, amb mesures de contractació pública sostenible»
- **Enlace:** https://contractaciopublica.cat/ca/detall-publicacio/11d02b68-ffda-455e-9986-2ff66b62ef0f/300946888
- **Tipo / procedimiento:** Servicios (CPV 72220000-3) · procedimiento abierto (art. 156 LCSP), tramitación ordinaria, varios criterios, sujeto a regulación armonizada (DOUE). Sin lotes.

**Qué piden.** Una oficina técnica (un ingeniero sénior/coordinador y un ingeniero júnior) que planifique, coordine y haga el seguimiento de los proyectos web del ICUB. El encargo incluye coordinar específicamente la web del Festival Grec y otros proyectos web que surjan, llevar el seguimiento y el reporting con herramientas de Microsoft 365 (cuadros de mando e informes al menos mensuales) y dar apoyo técnico en la definición de soluciones tecnológicas. También apoya al responsable del ICUB en el control del contrato de mantenimiento web. No incluye desarrollo directo. Exige formación en Drupal 10+ (40 h) y una franja común de disponibilidad de 9:00 a 14:00.

**Cuánto pagan.**
- Presupuesto base de licitación sin IVA: 57.953,80 € · con IVA: 70.124,10 € (IVA 21 %, 12.170,30 €). Es un presupuesto máximo estimativo por precios unitarios (DA 33.ª LCSP): ingeniero sénior/coordinador 66,44 €/h (545 h/año) e ingeniero júnior 27,18 €/h (800 h/año).
- Valor estimado: 278.178,24 € (sin IVA). Incluye el año inicial (57.953,80 €), 3 años de prórroga (173.861,40 €) y modificaciones previstas del 20 % (46.363,04 €).
- Duración: 1 año desde el 1/1/2027 (o desde la fecha del acta de inicio, si es posterior) · Prórrogas: hasta 3 años adicionales, obligatorias si se avisa con 2 meses de antelación; prórroga excepcional de hasta 9 meses si al vencimiento no se ha formalizado el nuevo contrato (cl. 3.3).
- Forma de pago: factura electrónica mensual por los servicios prestados ese mes. El ICUB la revisa y conforma en un máximo de 10 días naturales y, si la rechaza, el contratista tiene 10 días naturales para corregirla. Sin revisión de precios. Plazo de pago: no consta en el pliego.
- Lotes: no (art. 99.3 LCSP, motivado en el informe de necesidad)

**Baremo.**
| Criterio | Puntos | Cómo se calcula |
|---|---|---|
| B1. Propuesta metodológica y organización del servicio | 15 | Juicio de valor (sobre B): metodología 6, organización y reparto de tareas 5, adaptación al contexto del ICUB 4 |
| B2. Propuesta de coordinación y gobernanza | 15 | Juicio de valor: modelo de gobernanza 5, coordinación entre agentes 5, gestión de dependencias 5 |
| B3. Propuesta técnica de definición de soluciones digitales | 15 | Juicio de valor: análisis de necesidades 5, criterios técnicos 6, integración en el ecosistema 4 |
| C1. Oferta económica (precios unitarios) | 25 | Fórmula por precio unitario: sénior 15 pts (máx. 66,44 €/h) y júnior 10 pts (máx. 27,18 €/h) |
| C2. Mejora de los mecanismos de seguimiento | 10 | Automático: sistema avanzado de KPI/cuadros de mando 5; monitorización automatizada/dashboards 5 |
| C3. Mejora de la periodicidad y el detalle del reporting | 10 | Automático: informe quincenal adicional 3 o semanal adicional 5; informes ejecutivos con riesgos, desviaciones y medidas correctoras 5 |
| C4. Mejora de la gestión de riesgos e incidencias | 10 | Automático: clasificación y priorización 3; procedimientos de respuesta y escalado 3; registro y trazabilidad en herramientas corporativas 4 |
| **Total** | 100 | 45 por juicio de valor (sobre B) + 55 automáticos (sobre C) |

- **Fórmula del precio:** para cada precio unitario, el precio admisible más bajo (no anormal y no superior al máximo) se lleva los puntos máximos. El resto se puntúa con: Puntuació resultant = [(Preu unitari màx. − preu unitari ofert) / (preu unitari màx. − millor preu unitari ofert)] × Punts màx. La fórmula figura como imagen en la cl. 10.4.1. Los precios ofertados se aplican también a las prórrogas.
- **Baja temeraria / oferta anormalmente baja:** se presumen anormales las ofertas con un diferencial de más del 10 % por debajo de la media aritmética de las ofertas presentadas. Si hay un único licitador, la que suponga una baja superior al 20 % sobre el presupuesto neto de licitación. Se rechazan las que incumplan obligaciones del art. 149.4 LCSP y también si, en la audiencia, los costes salariales resultan inferiores a los de mercado.

**Cierre.** Feed oficial: 28 de diciembre de 2026 a las 12:00. El PCAP coincide en la hora límite (las 12:00 del último día, cl. 9.7) y remite la fecha al anuncio del perfil de contratante. Establece además que, si el anuncio del DOUE y el del perfil discrepan, prevalece el del DOUE (cl. 6 y 9.3; DOUE enviado el 24/11, con un plazo mínimo de 30 días naturales desde ese envío). Presentación exclusiva por el Portal de contratación electrónica del Ajuntament de Barcelona (https://seuelectronica.ajuntament.barcelona.cat/licitacioelectronica), no por Sobre Digital de la Generalitat, en sobres A, B y C. Se admite el envío en dos fases: hash al correo serveis_juridicsICUB@bcn.cat y oferta completa en 24 h.

**Fuentes:** PCAP portada; cl. 1.1, 1.2.1, 2.1 (PBL y precios unitarios), 2.2 (VEC), 3 (duración y prórrogas), 5, 6, 8.4, 9.3, 9.6-9.8, 9.12, 10.1-10.7 (criterios, fórmula y anormalidad), 17 (pagos), 18, 21 (modificaciones del 20 %); Annex V (modelo de oferta). PPT apdos. 1, 3.1-3.6, 4.1-4.3 y 5.3.
**Notas:** El precio pesa solo 25 puntos y los 45 de juicio de valor superan el 40 %; el pliego lo justifica por la naturaleza intelectual del servicio. El criterio de anormalidad habla de «ofertas», sin aclarar cómo se aplica con dos precios unitarios. Hay erratas en el pliego: la cl. 10.4.5 llama «judici de valor» a los criterios del sobre C, y en la tabla de la cl. 2.1.2 la Seguridad Social del perfil júnior figura como «576». Aun leyéndolo como 5,76, el desglose del júnior suma 27,14 €/h y no los 27,18 €/h que fija como máximo (el del sénior sí cuadra con 66,44). El feed coincide con el pliego en PBL sin IVA (57.953,80 €), VE (278.178,24 €) y duración (1 año).

---

### 3. Anonimización de documentos para el Portal de la Transparencia
- **Expediente:** PR-2027-50
- **Órgano de contratación:** Departament de la Presidència (Generalitat de Catalunya); unidad promotora: Direcció General de Govern Obert
- **Título oficial:** «Serveis de treballs tècnics de gestió documental especialitzat per a anonimitzar dades personals de documents que s'han de publicar al Portal de la Transparència» (literal, en catalán)
- **Enlace:** https://contractaciopublica.cat/ca/detall-publicacio/c95c7518-40bc-4aed-bf2d-e391ddb591e5/300948211
- **Tipo / procedimiento:** Servicios (CPV 72512000-7, servicios de gestión de documentos). Tramitación ordinaria y anticipada; procedimiento abierto simplificado abreviado (art. 159.6 LCSP), sin mesa de contratación, sin solvencia ni garantía definitiva exigidas.

**Qué piden.** Anonimizar los datos personales e identificativos (nombre, apellidos, DNI, n.º de expediente y de registro, direcciones, teléfonos, correos, firmas, CSV, QR, etc., y datos identificativos indirectos) de las resoluciones de solicitudes de acceso a la información pública (SAIP) y comunicaciones sustitutivas de todos los departamentos y entes de la Generalitat que se publican en el Portal de la Transparencia. Incluye recepción y preparación, entrega en PDF accesible conforme al Decret 209/2023, controles de calidad y corrección de errores. Volumen estimado para 2027: 6.715 SAIP; precio por unidad (documento anonimizado completo). Plazo máximo de entrega: 10 días; corrección de incidencias: máx. 120 horas (PPT).

**Cuánto pagan.**
- Presupuesto base de licitación sin IVA: 14.235,80 € · con IVA: 17.225,32 € (IVA 21 %: 2.989,52 €). Precios unitarios: máximo 2,12 €/unidad sin IVA (6.715 × 2,12). Presupuesto estimativo (DA 33.ª LCSP), sin volumen mínimo garantizado.
- Valor estimado: 51.248,88 € sin IVA (incluye el presupuesto, las dos posibles prórrogas y una posible modificación del 20 % por cada año de ejecución).
- Duración: del 1/1/2027 (o desde la aceptación de la adjudicación si es posterior) hasta el 31/12/2027 · Prórrogas: sí, por periodos máximo anuales, hasta el 31/12/2029 (preaviso 2 meses).
- Forma de pago: factura mensual tras la conformidad y aceptación del servicio (PPT 5); factura electrónica vía e.FACT (o FACe), pago en máx. 30 días naturales (PCAP cl. 17.2).
- Lotes: no (justificado en apartado A1).

**Baremo.**
| Criterio | Puntos | Cómo se calcula |
|---|---|---|
| Oferta económica (precio unitario) | 50 | Fórmula de la Directriu 1/2020 (ver abajo) |
| Reducción del plazo de entrega (máx. 10 días) | 30 | ≤5 días: 30 · 6 días: 20 · 7 días: 15 · 8 días: 10 · 9 días: 5 · 10 días: 0 |
| Capacidad de respuesta ante incidencias (plazo de corrección) | 20 | ≤24 h: 20 · ≤48 h: 15 · ≤72 h: 10 · ≤96 h: 5 · >96 h: 0 |
| **Total** | 100 | Todos los criterios son automáticos |

- **Fórmula del precio:** Pv = [1 − ((Ov − Om) / IL) × (1 / VP)] × Pc, donde Pv = puntuación de la oferta, Pc = puntos del criterio (50), Ov = precio unitario a valorar, Om = precio unitario mejor, IL = precio unitario máximo, VP = valor de ponderación = 1. Precios con 2 decimales; superar 2,12 € o bajar de 0,01 € = exclusión.
- **Baja temeraria / oferta anormalmente baja:** art. 149 LCSP y parámetros del art. 85 RGLCAP, teniendo en cuenta precio unitario y puntos no-precio. Con ≥3 licitadores: anormal si la puntuación no-precio supera (media de puntuaciones no-precio + media de las desviaciones absolutas) y, a la vez, el precio es inferior en más de un 20 % a la media aritmética de las ofertas (excluyendo de la media las superiores en más de 15 unidades porcentuales; si hay más de 3, la nueva media se calcula al menos sobre las 3 más bajas). Con 2 licitadores: una oferta es inferior en más de un 20 % a la otra y sus puntos no-precio superan en más de un 20 % los de la otra. Con 1 licitador: inferior en un 35 % al precio unitario máximo. Audiencia mínima de 5 días naturales.

**Cierre.** 9/12/2026 a las 14:00 (dato del anuncio/feed). El pliego no fija fecha: remite al anuncio («XX:X0 del dia establert en l'esmentat anunci»). Presentación electrónica en sobre único mediante Sobre Digital de la PSCP (perfil https://contractaciopublica.gencat.cat/perfil/presidencia).

**Fuentes:** PCAP Quadre de característiques apartados A, B1-B3, D, E, H1, H2, Q; PCAP cláusulas 8.2-8.3 y 17.2; Annex 2 (modelo de oferta); PPT apartados 2, 3 y 5.
**Notas:** Todos los criterios son automáticos (sin juicio de valor). El PPT 3.5.2 fija un plazo máximo de corrección de 120 h, mientras que el baremo puntúa a partir de ≤96 h (más de 96 h = 0 puntos). El PCAP exige solvencia en el apartado F pero el procedimiento abreviado la exime de acreditar.

---

### 4. Plataforma de clubes de lectura virtuales y licencias de ebooks para las Bibliotecas Públicas de Madrid
- **Expediente:** 300/2026/00590
- **Órgano de contratación:** Director General de Bibliotecas, Archivos y Museos (Ayuntamiento de Madrid, Área de Gobierno de Cultura, Turismo y Deporte; DIR3 LA0000826)
- **Título oficial:** «CONTRATO DE SUMINISTRO DE UNA PLATAFORMA PARA LA GESTIÓN DE CLUBS DE LECTURA VIRTUALES Y LAS LICENCIAS DE EBOOKS NECESARIAS PARA SU DESARROLLO»
- **Enlace:** https://contrataciondelestado.es/wps/poc?uri=deeplink:detalle_licitacion&idEvl=8B%2BBQLiuBxw3vLk2DU2Ddg%3D%3D
- **Tipo / procedimiento:** Suministro en modalidad de arrendamiento de una plataforma. Procedimiento abierto simplificado sumario (art. 159.6 LCSP), tramitación ordinaria, sin lotes y con pluralidad de criterios, todos valorables en cifras o porcentajes. CPV 30211300-4.

**Qué piden.** Arrendar una plataforma web para que la Red de Bibliotecas Públicas Municipales gestione sus clubes de lectura virtuales (el «Club de lectura de los gatos», iniciado en 2020). Debe soportar al menos 3 clubes simultáneos de 500 usuarios concurrentes cada uno, con chat, mensajes privados, foro, buscador, histórico, accesibilidad según el RD 1112/2018 e imagen corporativa. Además, el adjudicatario aporta un marketplace de ebooks en préstamo simultáneo (epub o PDF, lectura en streaming o descarga, DRM) y compra las licencias para una lectura mensual por sala de octubre a junio, con una demanda máxima de 900 usuarios al mes. Las licencias deben estar disponibles en 24 horas como máximo. También mantiene la plataforma (copias de seguridad diarias con 7 días de retención), da soporte de incidencias (3, 24 o 72 horas según gravedad) y ofrece una bolsa de formación de 12 horas al año.

**Cuánto pagan.**
- Presupuesto base de licitación sin IVA: 28.820,96 € · con IVA: 34.873,36 € (IVA 21 %, 6.052,40 €). Precio a tanto alzado, como presupuesto máximo determinado. Desglose: costes directos 25.964,83 € e indirectos 2.856,13 € (gastos generales 1.038,59 € y beneficio industrial 1.817,54 €). Anualidades con IVA: 2026 0 €, 2027 17.436,68 € y 2028 17.436,68 €.
- Valor estimado: 57.641,92 € sin IVA. Incluye la prórroga (equivale a 2 × 28.820,96 €). No hay modificaciones previstas ni ampliación del 10 %.
- Duración: 24 meses desde la fecha que fije la notificación de la adjudicación, con inicio previsto el 1/12/2026 · Prórrogas: hasta 24 meses más. El apartado 8 dice: «La duración máxima del contrato, incluida la prórroga será 4 años».
- Forma de pago: factura electrónica trimestral, cada una por el importe adjudicado dividido entre 8, enviada por FACe cuando supere 5.000 €. La Administración paga en 30 días desde que aprueba la conformidad. No hay abonos a cuenta ni revisión de precios.
- Lotes: no (justificado por el art. 99.3.b LCSP)

**Baremo.**
| Criterio | Puntos | Cómo se calcula |
|---|---|---|
| 1. Oferta económica | 35 | Porcentaje de descuento sobre el PBL sin IVA: Y = M × X / K |
| 2.1 Plazo de resolución de incidencias (se puntúa el tiempo de respuesta) | 20 | Suma por tramos. Gravedad alta (máximo del PPT 3 h): menos de 1 h, 12 puntos; de 1 a menos de 2 h, 10; de 2 a menos de 3 h, 8. Gravedad media (máximo 24 h): menos de 8 h, 6; de 8 a menos de 12 h, 4; de 12 a menos de 24 h, 3. Gravedad baja (máximo 72 h): menos de 24 h, 2; de 24 a menos de 72 h, 1. Sin reducción, 0 |
| 2.2 Plazo de disponibilidad de las licencias de ebooks (máximo del PPT 24 h) | 15 | Menos de 8 h, 15 puntos; de 8 a menos de 12 h, 10; de 12 a menos de 16 h, 5; de 16 a menos de 20 h, 3; de 20 a menos de 24 h, 1; 24 h, 0 |
| 2.3 Contenidos adicionales de la plataforma | 30 | 7,5 puntos por cada uno: alojamiento de audio y vídeo (mp3, mp4, AVI, MOV); sala de videoconferencia; programación de lecturas, actividades, chat y foros dentro de las salas; foro permanente general independiente de las salas |
| **Total** | 100 | |

- **Fórmula del precio:** Y = M × X / K, donde Y es la puntuación de la oferta, M la puntuación máxima (35 puntos), X el descuento ofertado sobre el PBL sin IVA y K el mayor descuento de las ofertas admitidas. El mayor descuento recibe 35 puntos y una oferta sin descuento recibe 0.
- **Baja temeraria / oferta anormalmente baja:** se evalúa la oferta en su conjunto, con una «baja total» que suma la baja en precio y unas bajas adicionales por los otros criterios:
  - Incidencias de gravedad alta: 0,40 %, 0,30 % o 0,20 %, según el tramo.
  - Incidencias de gravedad media: 0,10 %, 0,05 % o 0,04 %.
  - Incidencias de gravedad baja: 0,03 % o 0,02 %.
  - Disponibilidad de licencias: 0,50 %, 0,40 %, 0,30 %, 0,20 % o 0,10 %.
  - Contenidos adicionales: 0,10 % por cada uno.

  Umbrales: con un solo licitador, baja total superior a 25 unidades porcentuales. Con dos, la baja total que supere en 20 unidades porcentuales a la de la otra oferta. Con tres o más, la baja total que exceda en al menos 10 unidades porcentuales la media aritmética de las bajas totales de todas las ofertas admitidas. El licitador tiene 5 días hábiles para justificar su oferta.

**Cierre.** El PCAP no fija fecha ni hora: remite al anuncio («en los términos que figuren en el anuncio de licitación», cláusula 18). Según el feed, el plazo acaba el 11/12/2026 a las 23:59, y esa es la fecha que vale. La oferta se presenta electrónicamente en PLACSP (Plataforma de Contratación del Sector Público) en un único sobre o archivo electrónico, con la declaración responsable y la oferta de criterios valorables en cifras o porcentajes según el Anexo II. Se admite el envío en dos fases con huella «hash»: la oferta completa debe llegar en 24 horas, y si se entrega en soporte, se lleva al Registro del Área de Gobierno de Cultura, Turismo y Deporte. Hay que estar inscrito en el «correspondiente Registro Oficial de Licitadores» en la fecha final de presentación, o haber pedido la inscripción antes de esa fecha. La información adicional se pide hasta 8 días antes del fin del plazo.

**Fuentes:** PCAP cláusulas 14 (Registro Oficial de Licitadores), 18 (presentación en PLACSP y «hash»), 19-20 (sobre único), 21 (5 días para justificar la anormalidad), 25 (pago). Anexo I, apartados 1 (objeto, CPV y lotes), 2 (órganos), 4 (valor estimado), 5 (presupuesto y anualidades), 6 (revisión de precios), 7 (régimen de pagos), 8 (plazo y prórroga), 10 (procedimiento), 13 (forma de las proposiciones), 14 (criterios y fórmula), 15 (anormalidad), 22 (penalidades) y 26 (información adicional). PPT apartados 1, 2.1, 2.2 y 3.
**Notas:**
- Los datos del feed (28.820,96 € sin IVA, 34.873,36 € con IVA, valor estimado 57.641,92 € y 24 meses) coinciden con el pliego.
- No hay ningún criterio de juicio de valor: los 100 puntos son automáticos.
- El criterio 2.1 se titula «Plazo de resolución de incidencias», pero puntúa el tiempo de respuesta.
- El contrato se califica de suministro (arrendamiento), pero el apartado 24 justifica la falta de plazo de garantía por ser un «contrato de servicios de arrendamiento de una plataforma informática».
- La duración se cuenta desde la fecha de la notificación de la adjudicación, con inicio previsto el 1/12/2026, antes de que acabe el plazo de ofertas. La anualidad de 2026 es de 0 €.
- La fórmula del precio (Y = M × X / K) es una imagen dentro del PDF; el .txt solo trae la leyenda de las variables.

---

### 5. Suscripción SaaS de A3INNUVA (RR. HH. y nóminas) y mantenimiento para Calvià 2000
- **Expediente:** 2026-065
- **Órgano de contratación:** Gerencia Calvià 2000, S.A. (área de Organización y Sistemas; responsable del contrato: Julio Lozano)
- **Título oficial:** «CONTRATO MIXTO DE SUMINISTRO EN MODALIDAD SAAS DE LA APLICACIÓN DE GESTION DE RECURSOS HUMANOS Y NÓMINAS A3INNUVA Y SERVICIO DE MANTENIMIENTO»
- **Enlace:** https://contrataciondelestado.es/wps/poc?uri=deeplink:detalle_licitacion&idEvl=OBl0NRQx0YEmMOlAXxDEjw%3D%3D
- **Tipo / procedimiento:** Contrato mixto de suministro y servicio. Procedimiento abierto simplificado, tramitación ordinaria, no sujeto a regulación armonizada, licitación electrónica. Sin lotes. CPV principal 48450000-7 (otros: 48000000-8 y 48900000-7).

**Qué piden.** Migrar la gestión de nóminas de Calvià 2000 de A3EQUIPO (instalado en su intranet, que se queda sin soporte de actualizaciones) a A3INNUVA de Wolters Kluwer en suscripción SaaS: A3Innuva Laboral – Nóminas (hasta 800 trabajadores), módulo de formación y módulo WebServices, para 8 usuarios concurrentes. Incluye análisis funcional, configuración, migración completa de la base de datos de A3EQUIPO y puesta en marcha en un máximo de 30 días naturales desde el inicio. También incluye 3 años de soporte y mantenimiento: actualizaciones y cambios legales, atención al usuario de lunes a viernes de 9:00 a 16:00 por teléfono, correo y plataforma web, y formación a demanda. Se exige ser Partner Gold de Wolters Kluwer para A3INNUVA.

**Cuánto pagan.**
- Presupuesto base de licitación sin IVA: 60.450,00 € · con IVA: 73.144,50 € (IVA 21 %, 12.694,50 €). Se fija como presupuesto máximo para la duración inicial, con los precios máximos unitarios del modelo de oferta económica.
- Valor estimado: 60.450,00 € («Contrato inicial 3 años», art. 101 LCSP). No incluye prórrogas, porque no hay, ni modificaciones, porque el apartado S está vacío. Anualidades sin IVA: 2027 22.150 €, 2028 19.150 € y 2029 19.150 €.
- Duración: 3 años desde la formalización (la migración y puesta en marcha, en un máximo de 30 días naturales) · Prórrogas: no
- Forma de pago: factura mensual enviada al correo facturas@calvia2000.es en los 30 días siguientes a la entrega efectiva. Calvià 2000 aprueba los documentos de conformidad en 30 días desde la entrega y paga en 30 días desde esa aprobación (arts. 198.4 y 319 LCSP). Sin revisión de precios.
- Lotes: no

**Baremo.**
| Criterio | Puntos | Cómo se calcula |
|---|---|---|
| Valoración económica (fórmula) | 80 | (OfM / OfP) × PUN |
| Juicio de valor: demostración práctica del equipo de soporte sobre A3INNUVA en entorno de pruebas con datos ficticios. Se graba y se agenda en la semana siguiente a la apertura del sobre mixto | 20 | Suma de los 5 subcriterios siguientes |
| · 2.1 Conocimiento funcional de la aplicación (incluye uso de IA para gestionar consultas) | 4 | Escala: Excelente 100 % (4) · Buena 75 % (3) · Suficiente 50 % (2) · Insuficiente 25 % (1) · No realizada 0 % |
| · 2.2 Diagnóstico y resolución de incidencias | 5 | Metodología: identificar el origen, comprobar, determinar consecuencias, solucionar y verificar. El pliego no da escala de niveles |
| · 2.3 Conocimiento de la normativa laboral, fiscal y de Seguridad Social aplicada a nóminas | 3 | Escala: 100 % (3) · 75 % (2,25) · 50 % (1,5) · 25 % (0,75) · 0 % |
| · 2.4 Organización del soporte, priorización y escalado | 5 | Registro y trazabilidad, clasificación, prioridad, asignación, incidencias críticas para el cierre o pago de nóminas, coordinación y seguimiento. El pliego no da escala de niveles |
| · 2.5 Comunicación y atención al usuario | 3 | Escala: 100 % (3) · 75 % (2,25) · 50 % (1,5) · 25 % (0,75) · 0 % |
| **Total** | 100 | |

- **Fórmula del precio:** Puntos = (OfM / OfP) × PUN, donde PUN son los puntos del criterio precio (80), OfM el importe de la oferta menor válida y OfP el importe de la oferta del licitador.
- **Baja temeraria / oferta anormalmente baja:** el apartado K (parámetros del art. 149 LCSP) dice solo «Los indicados reglamentariamente», es decir, se remite a los criterios del art. 85 RGLCAP sin fijar porcentajes propios.

**Cierre.** El PCAP no da una fecha concreta. Fija el plazo en 15 días naturales desde el día siguiente a la publicación en el perfil del contratante (no SARA), con hora límite 23:59 h. Si se publicó el 24/11/2026, acaba el 09/12/2026 a las 23:59, que coincide con el feed. La presentación es por licitación electrónica, con la «herramienta de presentación electrónica de ofertas» y el plazo «indicado en la Plataforma de Contratación del Sector Público» (el perfil se aloja en la Plataforma de Contratación del Estado). Hay dos sobres: el sobre mixto, con la documentación administrativa y los criterios de juicio de valor, y el sobre de criterios cuantificables automáticamente, con el modelo de oferta. Las aclaraciones se piden hasta 2 días hábiles antes del fin del plazo.

**Fuentes:** PCAP: portada (procedimiento, tramitación, no SARA, licitación electrónica, objeto, CPV). Cuadro de características: A (presupuesto), A.5 (valor estimado), B.1 (anualidades), C (lotes), D (duración y prórroga), F.5 (habilitación), G (revisión de precios), I (presentación y plazo), K (anormalidad), O (pago) y R (penalidades ANS). Cuadro de criterios de adjudicación: A, B y C. PPT apartados 1 (objeto), 3.1 a 3.3 (solvencia, migración y soporte), 4 (formación), 6 (ANS) y 7 (plazo y duración).
**Notas:**
- Los datos del feed (60.450 € sin IVA, 73.144,50 € con IVA, valor estimado 60.450 €, 3 años y fin el 09/12/2026 a las 23:59) coinciden con el pliego.
- Hay un criterio de juicio de valor (20 puntos), pero consiste en una demostración práctica en directo, no en una memoria. Cada subcriterio lleva al lado un porcentaje sobre esos 20 puntos (20 %, 25 %, 15 %, 25 % y 15 %).
- El PPT (3.1) exige ISO 9001, ISO 14001, ISO 27001 y ENS de nivel medio. La solvencia técnica del PCAP (F.2) solo menciona ISO 9001 e ISO 14001.
- La solvencia económica es un volumen anual de negocio de 90.675 €, descrito como «una vez y media el valor anual del valor estimado», aunque 90.675 € es 1,5 veces el valor estimado total de los 3 años.
- El PCAP remite a unas cláusulas administrativas generales que se publican aparte en el perfil del contratante y no están en esta carpeta.
- Hay penalidades por incumplir los ANS: 150, 75, 35 o 15 € por incidencia crítica, alta, media o baja. Por disponibilidad mensual inferior al 99,9 %, 150 € al mes; inferior al 99,5 %, 300 € al mes.

---

### 6. Plataforma GLPI de gestión de tiques en SaaS (Diputación de Tarragona)
- **Expediente:** 8004330008-2026-0011604
- **Órgano de contratación:** Diputació de Tarragona (unidad de seguimiento: Tecnologia Municipal, Àrea d'Innovació i Tecnologia)
- **Título oficial:** «Subministrament de la plataforma de gestió de tíquets (GLPI) per la Diputació de Tarragona»
- **Enlace:** https://contractaciopublica.cat/ca/detall-publicacio/eed8f7af-3fd6-4bdd-b7a7-de98a64f5c05/300948818
- **Tipo / procedimiento:** Suministro · procedimiento abierto simplificado abreviado (art. 159.6 LCSP), tramitación ordinaria, pluralidad de criterios. Sin lotes.

**Qué piden.** Suministro de la plataforma GLPI en modalidad SaaS para la Diputación y los Consejos Comarcales del Camp de Tarragona, Terres de l'Ebre y Baix Penedès: licencia GLPI Network Standard (hasta 50 usuarios técnicos y 5.000 activos), alojamiento en nube privada del adjudicatario dentro del EEE con disponibilidad mensual mínima del 99,00 %, y licencia de mantenimiento avanzado (soporte L-V 8:30-15:00, paradas programadas fuera de horario, copia diaria con retención de 7 días, sesiones informativas). Debe entregar la plataforma operativa desde el primer día (catálogo de servicios, tiques, inventario, base de conocimiento), dar acceso a los datos mediante réplica de BD o API REST y devolver un volcado completo de la BD al terminar.

**Cuánto pagan.**
- Presupuesto base de licitación sin IVA: 57.600,00 € · con IVA: 69.696,00 € (IVA 21 %, 12.096,00 €)
- Valor estimado: 59.904,00 € (57.600,00 € de gasto + 2.304,00 € de modificaciones previstas del 4 %; sin prórrogas)
- Duración: 4 años (inicio previsto el 1/1/2027 o, si es posterior, en la formalización) · Prórrogas: no
- Forma de pago: pagos anuales al inicio de cada suscripción de licencia (2027, 2028, 2029 y 2030), una vez activada y comprobada por los técnicos de la Diputación. Factura electrónica Facturae por el punto general de entrada de la Diputación o e.Fact (AOC), con DIR3 L02000043 / L02000043 / GE0017682. Plazo de pago: no consta en el pliego.
- Lotes: no (justificado por tratarse de un sistema integrado SaaS)

**Baremo.**
| Criterio | Puntos | Cómo se calcula |
|---|---|---|
| Oferta económica | 20 | Fórmula (ver abajo); la mayor baja obtiene 20; importes sin IVA; ofertas por encima del PBL, excluidas |
| Mejora de la disponibilidad de la plataforma | 10 | Documento oficial del proveedor de nube: 99,01-99,49 % = 2; 99,50-99,74 % = 5; ≥ 99,75 % = 10 |
| Mejoras de mantenimiento | 15 | 3 apartados de 5 pts (opciones no acumulables A = 2 / B = 3,5 / C = 5): ampliación del horario de soporte; paradas de mantenimiento en franjas de menor impacto; política de copias de seguridad (hasta 2 copias/día, regla 3-2-1, retención de 60 días) |
| Plugins adicionales | 30 | Suma: control remoto integrado en GLPI 10; IA para clasificación y enrutado automático de tiques 10; asistente virtual/chatbot con IA generativa 5; mantenimiento predictivo de activos 5 |
| Explotación de datos e integración con herramientas de la Diputación | 15 | Mejora de la explotación de datos y analítica integrada 10; integración con SITMUN (API) 5 |
| Integración avanzada y movilidad | 10 | Notificaciones push en tiempo real (app o Teams/Slack/WhatsApp/Telegram) 7; gestión documental desde el móvil 3 |
| **Total** | 100 | Todos automáticos (declaración responsable + certificado del proveedor de nube) |

- **Fórmula del precio:** Pv = [1 − ((Ov − Om) / IL) × (1 / VP)] × P, con VP = 1 e IL = 57.600,00 € (P = 20 pts). Reconstruida a partir del texto extraído; el pliego solo define VP e IL (el «On:» no desarrolla Pv, Ov, Om ni P).
- **Baja temeraria / oferta anormalmente baja:** se mide sobre la puntuación total, no sobre el precio. 1 licitador: anormal si la oferta es un 25 % inferior al presupuesto de licitación **y** la puntuación en los criterios distintos del precio supera el 80 % de la puntuación total. 2 licitadores: si su puntuación total supera en más del 20 % a la puntuación total más baja. 3 o más: si su puntuación supera en más del 10 % la media aritmética de todas las puntuaciones; si hay puntuaciones por debajo del 90 % de la media, se excluyen y se recalcula la media con las restantes. Audiencia de 5 días hábiles para justificar (cl. 2.2.9).

**Cierre.** Feed oficial: 2 de diciembre de 2026 a las 14:00. El PCAP no fija fecha: remite al anuncio del perfil de contratante (cl. 2.2.1), así que prevalece la del anuncio. Presentación electrónica en sobre único mediante el sobre electrónico de la Plataforma de contratación electrónica de la Diputació de Tarragona (https://pdc.diputaciodetarragona.cat/), con alta previa en su Registro de licitadores (no por Sobre Digital de la Generalitat). Se admite el envío en dos fases: huella primero y oferta en un máximo de 24 h.

**Fuentes:** PCAP cuadro resumen apartados B, D, E, F, K, L, X; cl. 1, 2.1.6, 2.2.1, 2.2.4, 2.2.9, 3.1; Annex II (PBL), Annex IX (modelo de oferta), Annex XII (criterios y parámetros de anormalidad), Annex XVI (modificaciones del 4 %). PPT apdo. 1 (objeto, licencias, hosting, mantenimiento), 2 (arquitectura, soberanía, transición) y «2. Durada» (4 años).
**Notas:** Todos los criterios son automáticos, incluidos 80 puntos de «millores». El criterio 2.4.I (analítica integrada, 10 pts) no describe qué se exige. El modelo de oferta (Annex IX) no recoge el «Nivell Alt» (2 pts) de disponibilidad. El PCAP habla de SaaS, pero el PPT pide una instancia on-premise de GLPI en la nube privada del adjudicatario. El feed coincide con el pliego en PBL sin IVA (57.600 €), VE (59.904 €) y duración (4 años).

---

### 7. Mantenimiento de la firma biométrica VIDsigner y del control de presencia Evalos 8 (Ayuntamiento de Burgos, 2 lotes)
- **Expediente:** 2026000129/SERV/HAC
- **Órgano de contratación:** Concejal Delegado de Modernización Administrativa y Digitalización del Ayuntamiento de Burgos, por delegación de la Junta de Gobierno Local. Tramita la Sección de Contratación.
- **Título oficial:** «SERVICIO DE MANTENIMIENTO DE LOS SISTEMAS DE FIRMA BIOMÉTRICA Y CONTROL DE PRESENCIA» (PCAP). El PPT y el feed lo titulan «Servicio de mantenimiento del sistema de control de presencia y de las tabletas de firma electrónica biométrica».
- **Enlace:** https://contrataciondelestado.es/wps/poc?uri=deeplink:detalle_licitacion&idEvl=O9%2BDVW%2BvRuY4NavIWzMcHA%3D%3D
- **Tipo / procedimiento:** Servicios. Procedimiento abierto simplificado abreviado (art. 159.6 LCSP), no sujeto a regulación armonizada, con tramitación exclusivamente electrónica. No se admiten variantes. CPV 72500000, 72200000 y 72267000.

**Qué piden.** Mantenimiento correctivo, preventivo y adaptativo, nuevas versiones y parches, y soporte a usuarios en dos lotes:
- **Lote 1:** solución de firma electrónica biométrica VIDsigner (Validated ID). Firmas ilimitadas y hasta 10 tabletas activas a la vez. Incluye sustituir o reparar las tabletas averiadas. Soporte de lunes a viernes de 8:00 a 19:00, con ANS y una disponibilidad mínima del 99,5 %. Hay que ser fabricante o partner autorizado.
- **Lote 2:** aplicación de control de presencia y gestión de permisos y vacaciones Evalos 8 (Primion-Digitek, licencia >3000). Incluye licencias, soporte, nuevas versiones, adaptación al registro horario digital obligatorio y una bolsa de 50 horas anuales de asistencia técnica acumulables.

Servicio mayoritariamente remoto. Se exige certificación ENS: categoría ALTA para el lote 1 y MEDIA o superior para el lote 2.

**Cuánto pagan.**
- Presupuesto base de licitación sin IVA: 25.200,00 € · con IVA: 30.492,00 € (IVA 21 %, 5.292,00 €) para los 3 años
- Valor estimado: 42.000,00 €, que incluye los 3 años iniciales (25.200 €) y las 2 posibles prórrogas anuales (16.800 € = 8.400 €/año × 2)
- Duración: 3 años desde la fecha que fije la adjudicación. El PPT prevé el inicio el 1/11/2026 (lote 1) y el 15/11/2026 (lote 2), o la fecha del acta de inicio si se formaliza después · Prórrogas: anuales, hasta un máximo de 2 años en ambos lotes (art. 29.2 LCSP)
- Forma de pago: abonos mensuales según las prestaciones realizadas, contra factura conformada. Factura electrónica con DIR3: oficina contable GE0003029 (Intervención General – Contabilidad) y órgano gestor GE0003030 (Área Economía-Hacienda-Contratación-Patrimonio). La unidad tramitadora es «Comunicaciones internas - Informática».
- Lotes: 2. El pliego no limita los lotes a los que se puede licitar ni los que se pueden adjudicar a una misma empresa; el feed da un máximo de 2 en ambos casos.

| Lote | Objeto | Sin IVA/año | Con IVA/año | 3 años con IVA |
|---|---|---|---|---|
| 1 | Firma biométrica VIDsigner | 3.975,00 € | 4.809,75 € | 14.429,25 € |
| 2 | Control de presencia Evalos 8 | 4.425,00 € | 5.354,25 € | 16.062,75 € |
| | **Total** | 8.400,00 € | 10.164,00 € | 30.492,00 € |

**Baremo.**
| Criterio | Puntos | Cómo se calcula |
|---|---|---|
| Proposición económica (criterio automático único) | 100 | Fórmula sobre el porcentaje de baja del precio por anualidad, en cada lote |
| **Total** | 100 | |

- **Fórmula del precio:** «Pi = Pmax (Ofx/Ofi)». Pi es la puntuación de la oferta que se valora, Pmax la puntuación máxima (100 puntos), Ofx el «mayor porcentaje de baja que no incurra en temeridad» y Ofi el «porcentaje de baja de la oferta a valorar». Se aplica en ambos lotes, en función del precio por anualidad.
- **Baja temeraria / oferta anormalmente baja:** se aplican los criterios objetivos del **art. 85 del RGLCAP** (RD 1098/2001). En ese caso se sigue el procedimiento del art. 149.4 LCSP.

**Cierre.** Según el pliego, el plazo termina «a las 23;59 horas del décimo (10) día hábil» desde el día siguiente a la publicación del anuncio en la PLACSP. El anuncio y el feed lo fijan en el **10/12/2026 a las 23:59**. La presentación es exclusivamente electrónica en la **Plataforma de Contratación del Sector Público**, con la Herramienta de Preparación y Presentación de Ofertas y certificado electrónico. No se admiten ofertas por el Registro electrónico del Ayuntamiento. Se presenta un archivo electrónico único (A) con la declaración responsable del Anexo I y la oferta económica según el modelo. Hay que estar inscrito en el ROLECE, o haberlo solicitado, en la fecha final. El pliego no da una fecha concreta, sino una regla de cómputo, así que la fecha operativa es la del anuncio.

**Fuentes:** PCAP cláusulas 1 (objeto y lotes), 2 (órgano), 3 (presupuesto y valor estimado), 5 (duración y prórrogas), 8 (procedimiento), 9 (licitación electrónica), 10 (solvencia, eximida por el art. 159.6 b), 11 (criterio, fórmula y anormalidad), 12 (plazo y presentación), 13 (archivo único), 15 (documentación del mejor licitador, ENS), 20 (pagos) y modelo de proposición. PPT apartados 2 (objeto), 3 (duración e inicio), 4 (lote 1 y ANS), 5 (lote 2, bolsa de horas y ANS).
**Notas:**
- **Errata en el presupuesto:** el texto del PCAP (cl. 3 A) dice «30.942,00 Euros (IVA incluido)», pero su propia tabla, el desglose por lotes y el feed dan **30.492,00 €**. Esta ficha da por bueno 30.492 €.
- **La fórmula parece invertida:** con Pi = Pmax·(Ofx/Ofi), la oferta con menos baja sacaría más de 100 puntos y la de mayor baja solo 100. Una baja del 0 % deja la fórmula sin definir. Se transcribe tal como está en el pliego.
- El modelo de proposición cita el «Expte. 136/2026/TRAM», un número distinto del 2026000129/SERV/HAC del anuncio, probablemente la referencia interna de tramitación.
- Las fechas de inicio del PPT (1/11 y 15/11/2026) son anteriores al cierre del plazo. El propio PPT prevé que entonces se cuente desde el acta de inicio.
- El feed coincide con el pliego en el presupuesto sin IVA (25.200 €), con IVA (30.492 €), el valor estimado (42.000 €), los 3 años y el criterio único de precio (100).

---

### 8. Mantenimiento de equipos y aplicaciones informáticas del Parlamento Vasco (4 lotes)
- **Expediente:** 962/2026
- **Órgano de contratación:** Mesa del Parlamento Vasco (poder adjudicador: Parlamento Vasco / Eusko Legebiltzarra)
- **Título oficial:** «MANTENIMIENTO DE EQUIPOS Y APLICACIONES INFORMÁTICAS» (el PPT lo titula «Servicio de mantenimiento hardware y servicios software del Parlamento Vasco»)
- **Enlace:** https://www.contratacion.euskadi.eus/webkpe00-kpeperfi/es/contenidos/anuncio_contratacion/expjaso766292/es_doc/index.html
- **Tipo / procedimiento:** Servicios. Procedimiento abierto simplificado, tramitación ordinaria y anticipada, no sujeto a regulación armonizada. CPV 50323000-5, 50324000-2 y 72267100-0.

**Qué piden.** Mantenimiento onsite durante 2027, en la sede del Parlamento Vasco (c/ Becerro de Bengoa s/n, Vitoria-Gasteiz), de cuatro bloques de equipos:
- Lote 1: 4 servidores Huawei RH2288H, con asistencia hardware completa y respuesta en 8 horas laborables.
- Lote 2: librerías de cintas IBM TS3200 (2) y TS4300 (1).
- Lote 3: centralita Shoretel/Mitel con bolsa de 10 horas, que incluye gestión de incidencias de voz y administración gestionada (configuración, actualizaciones, informes).
- Lote 4: renovación del mantenimiento del entorno HPE SimpliVity 380 Gen10 (2 nodos).

Soporte telefónico 8x5. No es obligatorio el soporte del fabricante y no se permite subcontratar.

**Cuánto pagan.**
- Presupuesto base de licitación sin IVA: 45.700 € · con IVA: 55.297 € (IVA 21 %, 9.597 €)
- Valor estimado: 45.700 €. No incluye modificaciones, primas, opciones, prórroga ni el incremento del 10 % del art. 309.1, que aparecen en blanco en el cuadro de cálculo.
- Duración: 1 año, desde el 1 de enero de 2027 · Prórrogas: no
- Forma de pago: precio a tanto alzado con pagos parciales semestrales. Se presentan certificaciones de servicios en los 30 días siguientes a cada vencimiento; el responsable las aprueba en 30 días; luego se emite la factura electrónica en el Portal del Proveedor (https://enpresak.legebiltzarra.eus/). El abono se hace en 30 días desde la aprobación de la certificación.
- Lotes: 4, sin límite de lotes por licitador ni de lotes adjudicables a uno solo, y sin oferta integradora:

| Lote | Objeto | Sin IVA | IVA 21 % | Con IVA |
|---|---|---|---|---|
| 1 | Huawei | 3.700 € | 777 € | 4.477 € |
| 2 | Librerías de cintas | 12.000 € | 2.520 € | 14.520 € |
| 3 | Mitel | 17.000 € | 3.570 € | 20.570 € |
| 4 | HPE SimpliVity | 13.000 € | 2.730 € | 15.730 € |

**Baremo.**
| Criterio | Puntos | Cómo se calcula |
|---|---|---|
| Calidad técnica de la oferta (juicio de valor) | 25 | Se valora si existen y están detallados 5 apartados, a 5 puntos cada uno: índice, versión, autor y contacto; equipamiento a mantener; alcance del servicio; procedimiento de escalado de incidencias (teléfono, web, correo, app); medios humanos y técnicos y certificaciones personales y de empresa |
| Oferta económica (fórmula) | 75 | ((POE / POV) × 75) |
| **Total** | 100 | |

- **Fórmula del precio:** Puntos = (POE / POV) × 75, donde POE es el precio de la oferta más económica y POV el precio de la oferta que se valora. Se rechazan las ofertas que superen el presupuesto base del lote sin IVA.
- **Baja temeraria / oferta anormalmente baja:** en cuanto al precio, «no procede» (no hay umbral numérico). En cuanto a la oferta en su conjunto, se consideran anormales las que «no garanticen las condiciones salariales del personal».

**Cierre.** El pliego no da fecha de fin de presentación (las aclaraciones se piden hasta 6 días antes y se obtienen hasta 3 días antes de esa fecha). Según el feed/anuncio, el plazo acaba el 10/12/2026 a las 14:00. Se presenta por vía electrónica en la plataforma Kontratazio Publikoa Euskadin / Contratación Pública en Euskadi (Registro Telemático de Contratación Electrónica), en dos sobres: Sobre A con los requisitos previos y la oferta técnica de juicio de valor, y Sobre B con la oferta económica según el Anexo III.1. Manda la fecha del anuncio, porque el pliego no fija otra.

**Fuentes:** PCAP cláusulas específicas 1 (objeto y lotes), 3 (presupuesto por lote), 4 (valor estimado), 5 (precio y pagos), 6 (duración), 18.3 (sin subcontratación), 19 (órganos y registros), 20 (procedimiento y lotes), 21 (solvencia), 22 (criterios, fórmula y anormalidad), 24 (sobres), 26.1 (aclaraciones). Condiciones generales 12.2 (presentación electrónica) y 32 (pago). PPT apartados 1, 2, 2.1, 2.2 y 4.
**Notas:**
- En el PPT, el Lote 1 dice «durante el año 2025», pero el apartado 2.1 y el PCAP fijan el servicio en 2027 (inicio el 1/1/2027). Parece texto reutilizado.
- El PCAP establece pagos semestrales; el PPT (2.2) dice «la facturación se efectuará sobre el total ofertado mediante emisión del correspondiente documento». Prevalece el PCAP.
- El pliego no dice expresamente que el baremo se aplique por lote, aunque el presupuesto, la solvencia y el rechazo de ofertas van por lote.
- Combina juicio de valor (25) con fórmula (75) dentro de un abierto simplificado; por eso hay dos sobres.
- La solvencia mínima es por lote: volumen de negocio de 4.255 / 13.800 / 19.550 / 14.950 € y un trabajo similar de más de 2.500 / 8.000 / 11.500 / 8.500 € en 2023–2025. Puede sustituirse por la clasificación V-3-1.
- El valor estimado (45.700 €) y la duración (1 año) del feed coinciden con el pliego. El feed da 45.700 € «sin IVA» como total; es la suma de los 4 lotes.

---

### 9. Licencias DocuWare y bolsa de horas técnicas (Ayuntamiento de Santander)
- **Expediente:** 310/26
- **Órgano de contratación:** Junta de Gobierno del Ayuntamiento de Santander (tramita el Servicio de Compras)
- **Título oficial:** «Suministro de Licencias DocuWare y bolsa de horas para actuaciones técnicas de la plataforma.» (título del anuncio/feed; el PPT lo describe como «suministro de licencias DocuWare, incluyendo su renovación, actualización y derechos de uso asociados»)
- **Enlace:** https://contrataciondelestado.es/wps/poc?uri=deeplink:detalle_licitacion&idEvl=3eYPthX%2B0J4ZDGvgaZEVxQ%3D%3D
- **Tipo / procedimiento:** Suministro. El PCAP es el «Pliego tipo de cláusulas administrativas particulares para la contratación del suministro por el procedimiento abierto». La modalidad concreta (ordinario, simplificado o súper-simplificado) la fija el Cuadro de características (cl. 9), que no está entre los documentos. CPV 48218000 (dato del feed).

**Qué piden.** Licencias, suscripciones, actualizaciones y componentes para mantener operativo el DocuWare que el Ayuntamiento ya tiene instalado **on-premise** (no se admite migrar a cloud/SaaS):
- archivadores, Desktop Apps y autoarchivado, procesamiento de documentos, Autoindex, usuarios con LDAP/AD y auditoría;
- integraciones por servicios web y webhooks con el control de presencia y con la aplicación de Servicios Sociales;
- actualizaciones, parches y soporte del fabricante.

Como prestación accesoria hay una bolsa de 50 horas de consultoría técnica para actualizar, adaptar o migrar la plataforma. Esas horas se consumen a demanda durante todo el contrato. El adjudicatario debe tener ISO 27001 e ISO 9001 y ser partner oficial DocuWare de nivel Gold o equivalente.

**Cuánto pagan.**
- Presupuesto base de licitación sin IVA: 23.170,00 € · con IVA: 28.035,70 € (IVA 21 %, 4.865,70 €). Las cifras salen del desglose del PPT, apdo. 15:

| Concepto | Base | IVA 21 % | Total |
|---|---|---|---|
| Licencias 2027 | 5.600,00 € | 1.176,00 € | 6.776,00 € |
| Licencias 2028 | 5.720,00 € | 1.201,20 € | 6.921,20 € |
| Licencias 2029 | 5.850,00 € | 1.228,50 € | 7.078,50 € |
| Bolsa de horas (50 h) | 6.000,00 € | 1.260,00 € | 7.260,00 € |
| **Total** | **23.170,00 €** | **4.865,70 €** | **28.035,70 €** |

- Valor estimado: 23.170 € según el feed. No consta en el pliego, porque el PCAP remite al Cuadro de características (cl. 5). Tampoco consta qué incluye.
- Duración: 36 meses, del 1/1/2027 al 31/12/2029 (PPT apdo. 1) · Prórrogas: No consta en el pliego. El PCAP solo dice que cabe prórroga «en el supuesto de que la Cuadro de características así lo prevea» (cl. 7).
- Forma de pago: con factura del suministro realizado. Por encima de 5.000 € la factura se presenta obligatoriamente en FACe; si no llega, puede presentarse en el Registro General. El responsable del servicio la conforma y se adjunta el acuerdo o resolución que la justifica. DIR3 L01390759 para la oficina contable, el órgano gestor y la unidad tramitadora. Se abona en los 30 días siguientes a la expedición. La periodicidad de la facturación «se especificará en la Cuadro de características», que no está, así que no consta (PCAP cl. 29 y 31).
- Lotes: No consta en el pliego. El feed no recoge lotes y el PPT trata el objeto como un único suministro.

**Baremo.**
| Criterio | Puntos | Cómo se calcula |
|---|---|---|
| Precio (según el feed, automático) | 75 (según el feed) | No consta en el pliego |
| Experiencia en años en DocuWare (según el feed, automático) | 25 (según el feed) | No consta en el pliego |
| **Total** | 100 | |

- **Fórmula del precio:** No consta en el pliego. El PCAP remite al Cuadro de características (cl. 15, Sobre C).
- **Baja temeraria / oferta anormalmente baja:** No consta en el pliego. El PCAP dice que «el cuadro de características especificará en qué circunstancias» una oferta es anormal y que se seguirá el procedimiento del art. 149 LCSP (cl. 18).

**Cierre.** El pliego no da fecha. El cuadro de características debía fijar el plazo (cl. 9). Según el feed y el anuncio, se cierra el **10/12/2026 a las 23:59**. La presentación es obligatoriamente electrónica en la **Plataforma de Contratación del Sector Público** (https://www.contrataciondelestado.es), con certificado electrónico, en uno, dos o tres sobres electrónicos según el Cuadro de características (PCAP cl. 15). Manda la fecha del anuncio, porque el pliego no fija otra.

**Fuentes:** PCAP cláusulas 5 (valor estimado y presupuesto), 7 (duración y prórroga), 9 (modalidades de procedimiento), 15 (presentación electrónica en la PLACSP y sobres A, B y C), 18 (anormalidad), 29 y 31 (facturación y pago). PPT apartados 1 (objeto, duración y periodo), 2–12 (alcance técnico), 13 (certificaciones y partner), 15 (desglose del presupuesto) y 16 (bolsa de horas). Feed de la PLACSP para el valor estimado, los criterios y la fecha de cierre.
**Notas:**
- **Falta el Cuadro de características, la carátula que concreta el pliego tipo.** El PCAP de la carpeta es solo el pliego tipo genérico del Ayuntamiento, firmado el 12/11/2026, y remite a ese cuadro para el procedimiento, el valor estimado, las prórrogas, los criterios, la fórmula, la anormalidad, el número de sobres y la periodicidad de pago. Ninguno de esos datos se puede verificar con el pliego.
- Según los tramos del propio PCAP (cl. 9), un valor estimado de 23.170 € (menos de 60.000 €) corresponde a un abierto súper-simplificado (art. 159.6). El pliego no lo dice de forma expresa. En el feed, el procedimiento lleva el código 14.
- Los criterios del feed son los dos automáticos: precio 75 y años de experiencia en DocuWare 25. El pliego tipo prevé un Sobre B de juicio de valor, pero el feed no recoge ningún criterio de ese tipo.
- Al extraer el PPT con `-layout` se descuadra la tabla del apdo. 15. La tabla de arriba se ha reconstruido extrayendo sin layout la página 5 del PDF.
- Los 36 meses del feed coinciden con el PPT.

---

### 10. Soporte y mantenimiento de 10 licencias perpetuas CA-Plex (Vitoria-Gasteiz)
- **Expediente:** 2026/CO_SSUM/0046
- **Órgano de contratación:** Ayuntamiento de Vitoria-Gasteiz. Departamento de Modernización de la Administración (TI). En los datos de factura figura como órgano gestor la Dirección General de Tecnologías de la Información (LA0007218).
- **Título oficial:** «RENOVACIÓN SOPORTE Y MANTENIMIENTO DE 10 LICENCIAS PERPETUAS CA-PLEX»
- **Enlace:** https://www.contratacion.euskadi.eus/webkpe00-kpeperfi/es/contenidos/anuncio_contratacion/expjaso766529/es_doc/index.html
- **Tipo / procedimiento:** Suministro. Procedimiento abierto supersimplificado («Simplificado de menor cuantía (supersimplificado)»), tramitación ordinaria/anticipada. CPV 48218000.

**Qué piden.** Soporte y mantenimiento de primer nivel, en castellano, de las 10 licencias perpetuas CA-Plex 7.x del Ayuntamiento, del 1 de enero de 2027 al 31 de diciembre de 2029. El soporte vigente acaba en diciembre de 2026. El adjudicatario tiene que ser distribuidor autorizado de CA-Plex, estar homologado por Broadcom para dar soporte y acreditar más de 2 años de experiencia. La oferta debe incluir el precio total, los niveles de servicio del fabricante y la consulta al soporte del fabricante.

**Cuánto pagan.**
- Presupuesto base de licitación sin IVA: 44.628,09 € · con IVA: 54.000,00 € (IVA 21 %, 9.371,91 €)
- Valor estimado: 44.628,09 € (IVA excluido). Prórrogas: 0,00 €; modificaciones: 0,00 €. Solo el tipo de licitación.
- Duración: 36 meses, del 1/1/2027 al 31/12/2029 · Prórrogas: no
- Forma de pago: pago anual, sin abonos a cuenta. Anualidades con IVA de 18.000 € en 2027, 2028 y 2029. Factura electrónica obligatoria si es ≥ 5.000 € con IVA, en www.vitoria-gasteiz.org/facturas (códigos DIR3 LA0006915 / LA0007218 / LA0007060). El Ayuntamiento paga en 30 días desde la conformidad; si no, se devengan intereses de demora (Ley 3/2004).
- Lotes: no («prestación unitaria que no admite división»)

**Baremo.**
| Criterio | Puntos | Cómo se calcula |
|---|---|---|
| Oferta económica | 75 | Fórmula proporcional al porcentaje de baja (ver abajo) |
| Mejora 2.1: experiencia | 10 | 2 puntos por cada año de experiencia por encima de 5 (sin fracciones de año) |
| Mejora 2.2: consultas fuera del soporte oficial | 15 | 0,5 puntos por cada consulta que pueda hacerse fuera del soporte oficial durante el contrato |
| **Total** | 100 | |

- **Fórmula del precio:** Puntuación oferta = puntuación máxima × (Baja oferta / Baja máxima), donde «Baja oferta» es el porcentaje de baja de la oferta valorada y «Baja máxima» el mayor porcentaje de baja de las ofertas presentadas. Si la mayor baja de las ofertas admitidas es inferior al 10 %, la Baja máxima vale 10 %.
- **Baja temeraria / oferta anormalmente baja:** art. 149 LCSP aplicando los criterios objetivos del art. 85 RGLCAP. En empresas del mismo grupo (art. 42.1 del Código de Comercio) solo cuenta la oferta más baja. Se rechazan las ofertas anormalmente bajas por incumplir normas de subcontratación o las obligaciones medioambientales, sociales o laborales (art. 149.4 LCSP).

**Cierre.** El pliego no da fecha: remite a «la fecha y hora establecidas en el anuncio de licitación». Según el feed/anuncio, el plazo acaba el 16/12/2026 a las 14:00. Se presenta solo por vía electrónica en la Plataforma de Contratación Pública de Euskadi (https://www.contratacion.euskadi.eus), con un único sobre electrónico: declaración responsable (Anexo I) y proposición del Anexo X, que recoge precio, experiencia y consultas extra. Manda la fecha del anuncio, porque el pliego no fija otra.

**Fuentes:** PCAP Carátula Punto 1º (objeto, presupuesto, valor estimado, anualidades, plazo, prórrogas, procedimiento, pago), Punto 2º (solvencia eximida, art. 159.6), Punto 3º (criterios y fórmula), Punto 5º (anormalidad), cl. 9.1–9.2 a) (presentación), cl. 16 y 23 (pagos e intereses), Anexo X (modelo de proposición). PPT apartados 1 (objeto) y 3 (especificaciones).
**Notas:**
- En el cuadro de valor estimado del PCAP el TOTAL aparece como 44.628,08 €, un céntimo menos que el tipo de licitación (44.628,09 €). El feed da 44.628,09 €.
- Los 25 puntos de «mejoras» son automáticos (se declaran como cifras en el Anexo X), no de juicio de valor. Hay un posible choque: el PPT exige solo más de 2 años de experiencia, pero la mejora puntúa a partir de 5. Los 10 puntos máximos se alcanzan con 10 años o más y los 15 con 30 consultas extra.
- En la carátula, «Único criterio de adjudicación: precio más bajo» aparece marcado como No.
- Se exime de acreditar solvencia (art. 159.6 LCSP), pero hay que estar inscrito en ROLECE o en el registro autonómico en la fecha final de presentación.
- Los datos del feed (44.628,09 € sin IVA, valor estimado 44.628,09 €, 3 años) coinciden con el pliego, salvo el céntimo del TOTAL.

---

### 11. Suscripciones del software de dictado Invox para el Instituto de Medicina Legal de Galicia (AMTEGA)
- **Expediente:** AMT-2027-0009 (ID de publicación en Contratos Públicos de Galicia: 829652)
- **Órgano de contratación:** Axencia para a Modernización Tecnolóxica de Galicia (AMTEGA)
- **Título oficial:** «AMT-2027-0009: Contratación da subministración das subscricións do software comercial para a textualización e o ditado Invox no Instituto de Medicina Legal de Galicia»
- **Enlace:** https://www.contratosdegalicia.gal/licitacion?N=829652
- **Tipo / procedimiento:** Suministro; abierto simplificado abreviado; tramitación ordinaria; Ley 9/2017.

**Qué piden.** Suministro de las suscripciones del software comercial de reconocimiento de voz y dictado Invox, que transcribe el dictado a texto, para el Instituto de Medicina Legal de Galicia. CPV 48000000 (paquetes de software y sistemas de información). Ejecución en las cuatro provincias gallegas.

**Cuánto pagan.**
- Presupuesto base de licitación con IVA: 29.040,00 € → sin IVA: 24.000,00 € (IVA 21 %).
- Valor estimado: 24.000,00 € sin IVA.
- Duración, prórrogas y forma de pago: **en el PCAP, pendiente de verificar** (ver Notas).
- Lotes: no.

**Baremo.** Pendiente de verificar en el PCAP (ver Notas). Al ser un abierto simplificado abreviado (art. 159.6 LCSP), lo esperable es que el único criterio sea el precio; no lo afirmo sin el pliego.

**Cierre.** 11/12/2026 a las 14:00. Presentación electrónica en SILEX, la plataforma de licitación electrónica de la Xunta (https://www.conselleriadefacenda.es/silex). Difusión en Contratos Públicos de Galicia: 24/11/2026 13:25. Contacto: 981 545 285 · consultas-licitacions.amtega@xunta.gal.

**Fuentes:** ficha oficial del procedimiento en Contratos Públicos de Galicia (datos generales, económicos y de presentación) y feed de plataformas agregadas de la PLACSP.
**Notas:** los pliegos (PCAP y PPT en castellano y gallego, publicados el 24/11/2026 13:25) solo se descargan tras un reCAPTCHA de la web de la Xunta, y no lo he automatizado. Para completar la ficha hay que bajar a mano el PCAP y el PPT en castellano y pasarlos por el mismo extractor. Hay que tenerlo en cuenta al automatizarlo de verdad: Galicia publica los datos en el feed agregado, pero los documentos quedan detrás del captcha.

---

### 12. Renovación de la licencia Signals ChemDraw University Edition Medium (Universidad de Sevilla)
- **Expediente:** 26/ANT/59252
- **Órgano de contratación:** Rectorado de la Universidad de Sevilla (c/ San Fernando, 4, 41004 Sevilla; CIF Q4118001I). Tramita el Servicio de Contratación del Área de Contratación y Patrimonio.
- **Título oficial:** «SUMINISTRO FINAL DE LA LICENCIA SIGNALS CHEMDRAW UNIVERSITY EDITION MEDIUM 151 A 300 USUARIOS CON COBERTURA DE SERVICIOS DE MANTENIMIENTO Y SOPORTE, SIENDO NECESARIA PARA LA DOCENCIA EN LA UNIVERSIDAD DE SEVILLA» (resolución de aprobación, GEN_4). El PPT lo titula «Contratación del suministro de la licencia Signals ChemDraw University Edition Medium (151 a 300 usuarios), con cobertura de mantenimiento y soporte de un año».
- **Enlace:** https://contrataciondelestado.es/wps/poc?uri=deeplink:detalle_licitacion&idEvl=QbMA4HVOSVV9PLkba5eRog%3D%3D
- **Tipo / procedimiento:** Suministro. La resolución de aprobación (GEN_4) declara la **tramitación ordinaria** y adjudica «por el procedimiento Abierto». La memoria justificativa (GEN_5) concreta la modalidad: **«Art. 159.6 LCSP "Abierto simplificado por valor inferior a 60.000/80.000"»**, es decir, el supersimplificado. Admite expresamente a empresas no inscritas en el ROLECE y no exige garantía definitiva. El certificado de retención de crédito (GEN_6) la marca como tramitación anticipada, con cargo al ejercicio 2027. CPV 48000000 (dato del feed).

**Qué piden.** Renovar la licencia Signals ChemDraw University Edition Medium (151 a 300 usuarios), software de cálculo, diseño espacial de estructuras y dibujo de moléculas, para la docencia en varios centros de la Universidad. La licencia actual estuvo vigente del 11/11/2025 al 10/11/2026. El contrato incluye:
- la dotación de la licencia para los centros;
- soporte técnico telefónico durante todo el contrato;
- actualización automática de versiones durante su vigencia.

(PPT y memoria GEN_5.)

**Cuánto pagan.**
- Presupuesto base de licitación sin IVA: 21.098,00 € · con IVA: 25.528,58 € (IVA 21 %, 4.430,58 €). Fuente: resolución de aprobación del expediente y del gasto (GEN_4), coincidente con el feed.
- Valor estimado: 21.098,00 € sin IVA, calculado con «precios estimativos de mercado». Lo forman el importe de licitación (21.098 €), prórrogas por 0,00 € y modificaciones previstas por 0,00 € (memoria GEN_5; también la orden de inicio GEN_2).
- Duración: **1 año** según la orden de inicio (GEN_2: «por un período de 1 año») y el PPT («mantenimiento y soporte de un año»). El feed da 10 meses · Prórrogas: **no**, la memoria valora las prórrogas en 0,00 € (GEN_5).
- Forma de pago: se paga el suministro efectivamente entregado y recibido de conformidad, «de una sola vez o parcialmente», según el art. 198 LCSP. La factura es electrónica y se presenta **obligatoriamente en FACe**; la Universidad advierte de que nunca la pedirá por correo electrónico (PCAP cl. 16, «Información general» del PCAP y nota informativa GEN_3). El gasto se aprueba con cargo a la partida 18605110 422 22002, anualidad 2027 (GEN_4 y GEN_6). Los códigos DIR3 y el calendario de facturación no constan en el pliego ni en la documentación publicada en el feed, porque están en el Anexo I, que no está disponible.
- Lotes: **no**. La memoria dice: «Se desaconseja la división en lotes al tratarse de un único suministro de licencias» (GEN_5).

**Baremo.**
| Criterio | Puntos | Cómo se calcula |
|---|---|---|
| Valoración económica del precio (único criterio, automático) | 100 | Fórmula: no consta en el pliego ni en la documentación publicada en el feed |
| **Total** | 100 | |

Fuente: memoria justificativa (GEN_5), que también figura en el feed: «Valoración económica del precio (100 puntos)», justificado porque «nadie puede ofrecer algo distinto a lo que se solicita».

- **Fórmula del precio:** No consta en el pliego ni en la documentación publicada en el feed. Está en el Anexo III del PCAP, que no está disponible.
- **Baja temeraria / oferta anormalmente baja:** No consta en el pliego ni en la documentación publicada en el feed. El PCAP solo dice que se clasifican las ofertas «que no hayan sido declaradas desproporcionadas o anormales» (cl. 10.6) y no da umbral.

**Cierre.** El feed y el anuncio fijan el fin del plazo el **10/12/2026 a las 18:00**. Ningún documento local da otra fecha, así que manda la del anuncio. La licitación es **exclusivamente electrónica** en la **Plataforma de Contratación del Sector Público (PLACE)**, «único medio admitido». Presentarla en papel, por registro electrónico o por correo supone la exclusión (nota informativa GEN_3). Las consultas se hacen solo por el apartado de preguntas y respuestas de la licitación. En el archivo 1 van únicamente las declaraciones responsables firmadas (Modelos A y B); la capacidad y la solvencia solo se acreditan si se resulta propuesto adjudicatario (GEN_3). La oferta económica se ajusta al Modelo C (PCAP cl. 9.1).

**Fuentes:** GEN_2 (orden de inicio del 04/11/2026: objeto, 1 año, valor estimado). GEN_3 (nota informativa: presentación electrónica en PLACE, archivos, FACe). GEN_4 (resolución del 19/11/2026 que aprueba el expediente y el gasto: importes, tramitación ordinaria, procedimiento abierto, partida). GEN_5 (memoria justificativa del 03/11/2026: valor estimado desglosado, sin prórrogas ni lotes, art. 159.6, criterio único de precio y solvencia según el Anexo IV). GEN_6 (retención de crédito: tramitación anticipada, anualidad 2027). PCAP «Información general» y cláusulas 8, 9.1, 10.6 y 16. PPT, página única.
**Notas:**
- **Siguen faltando los Anexos I a IV del PCAP**, que se publicaron como «04 ANEXOS PCAP.pdf» y no están en la carpeta. Por eso no se pueden confirmar ni la fórmula del precio ni el criterio de anormalidad.
- Hay tres datos que no cuadran entre los documentos:
  - **Duración:** el feed da 10 meses; la orden de inicio y el PPT dicen 1 año.
  - **Procedimiento:** la resolución de aprobación dice «Abierto» y el PCAP habla de «abierto (arts. 156 a 159)»; la memoria elige el art. 159.6, el supersimplificado. El feed le asigna el código 14, el mismo que a la licitación de Burgos, que es un 159.6.
  - **Gasto:** el gasto aprobado y retenido es de 25.130,00 € (GEN_4 y GEN_6), por debajo del presupuesto con IVA de 25.528,58 € que aprueba la misma resolución. Faltan 398,58 € de crédito.
- La orden de inicio (GEN_2) y la retención de crédito (GEN_6) hablan de «150 a 300 usuarios»; el resto de documentos dice 151 a 300.
- Solvencia según el feed y el Anexo IV (no disponible): volumen anual de negocios de al menos 1 vez el valor estimado, y servicios similares por al menos el 50 % del valor estimado en el año de mayor ejecución. No hay que acreditarla si se está inscrito en el ROLECE o en el Registro de Licitadores de Andalucía con los datos necesarios (GEN_5).
- La licencia actual venció el 10/11/2026 (PPT) y la licitación cierra el 10/12/2026. El gasto se imputa a 2027.

---

### 13. Tres licencias Autodesk AEC Collection (3 años) con soporte técnico (Ayuntamiento de Antequera)
- **Expediente:** 2026CONTRA000112
- **Órgano de contratación:** Ayuntamiento de Antequera. El órgano de contratación es el Teniente de Alcalde Delegado de Deportes y Contratación (PCAP cl. 21.1; en el feed, «Teniente de Alcalde de Contratación del Ayuntamiento de Antequera»).
- **Título oficial:** «CONTRATO MIXTO DE SUMINISTRO Y SERVICIOS POR PROCEDIMIENTO ABIERTO SIMPLIFICADO DE LICENCIAS DE SOFTWARE AUTODESK PARA TRES PUESTOS DEL DEPARTAMENTO DE URBANISMO PARA LA IMPLANTACIÓN DE LA METODOLOGÍA BIM EN EL AYUNTAMIENTO DE ANTEQUERA Y SOPORTE TÉCNICO NECESARIO PARA SU INSTALACIÓN Y MANTENIMIENTO» (encabezado del PCAP)
- **Enlace:** https://contrataciondelestado.es/wps/poc?uri=deeplink:detalle_licitacion&idEvl=Qyvu%2BZ7rojcaF6cS8TCh%2FA%3D%3D
- **Tipo / procedimiento:** Contrato mixto de suministro y servicios (art. 18 LCSP). La prestación principal es el suministro, así que se licita y adjudica con las normas de suministros. Procedimiento abierto simplificado con tramitación anticipada. Sin lotes ni variantes. CPV 48321000-4.

**Qué piden.** Suscripción de 3 licencias de Autodesk Architecture, Engineering and Construction Collection durante 3 años para Urbanismo y Obras, para implantar la metodología BIM. Deben incluir las últimas versiones de, al menos, Revit, Civil 3D, AutoCAD, InfraWorks, Navisworks Manage, Autodesk Docs, Advance Steel, ReCap Pro, Robot Structural Analysis, 3ds Max, Vehicle Tracking y otros. Las suscripciones se entregan en 1 mes desde la firma. Además, hay que dar soporte técnico de instalación y mantenimiento durante el contrato: actualizaciones, herramientas de administración de licencias y un técnico especializado con ISO 20000-1 y más de 5 años en soporte a la Administración. Los defectos se corrigen en 5 días hábiles.

**Cuánto pagan.**
- Presupuesto base de licitación sin IVA: 33.600,00 € · con IVA: 40.656,00 € (IVA 21 %, 7.056,00 €). De la base, 30.000 € son las 3 suscripciones y 3.600 € la instalación y el soporte (1.200 €/año). Por anualidades: 2027, 31.200 €; 2028, 1.200 €; 2029, 1.200 €.
- Valor estimado: 33.600 € sin IVA. Coincide con el presupuesto sin IVA, ya que no hay prórrogas y el pliego no menciona modificaciones.
- Duración: 36 meses desde la formalización (PCAP cl. 7). El PPT (apdo. 8) y el PCAP (cl. 2) fijan la vigencia del 1/2/2027 al 31/1/2030 · Prórrogas: no («sin posibilidad de prórroga»). No hay revisión de precios.
- Forma de pago: el suministro se paga entregado y recibido, contra factura conformada y acta de recepción cuando proceda. El soporte anual se paga «al término de cada período». El PPT fija 4 facturas: 30.000 € tras instalar las licencias en los 3 equipos y 1.200 € al final de cada uno de los 3 años de soporte. La factura es electrónica cuando lo exige la Ley 25/2013, con oficina contable LA0002816, órgano gestor LA0002220 y unidad tramitadora LA0002220. Se presenta en 30 días y se abona en 30 días desde la conformidad (art. 198 LCSP).
- Lotes: no («No se establece la posibilidad de la división del objeto de contrato en lotes»).

**Baremo.**
| Criterio | Puntos | Cómo se calcula |
|---|---|---|
| Criterio 1: menor oferta económica sobre el presupuesto base de licitación (automático, único criterio) | 100 | 100 puntos a la oferta admitida más baja; el resto, en proporción. Se usan dos decimales |
| **Total** | 100 | |

- **Fórmula del precio:** «Pt=(Ofx/Oft) x Pmax». Pt es la puntuación de la oferta que se valora, Ofx la oferta más baja, Oft la oferta que se valora y Pmax la puntuación máxima (100 puntos).
- **Baja temeraria / oferta anormalmente baja:** solo respecto del precio, «de acuerdo con los parámetros establecidos en el **artículo 85 del RGLCAP**». Las ofertas en presunción de anormalidad tienen 5 días hábiles para justificarse (art. 149.4 LCSP). Después hay informe técnico y la Mesa propone admitirlas o excluirlas. Se rechazan si incumplen obligaciones medioambientales, sociales o laborales, o la normativa de subcontratación.

**Cierre.** Según el pliego, el plazo es de 15 días naturales desde el día siguiente a la publicación del anuncio en el perfil de contratante (PCAP cl. 9.2). Con la publicación del 24/11/2026, vence el 09/12/2026. El anuncio y el feed fijan el **09/12/2026 a las 23:59**; la hora solo está en el anuncio. La presentación es exclusivamente electrónica con la Herramienta de Preparación y Presentación de Ofertas de la **Plataforma de Contratación del Sector Público**. No se admiten otros medios ni portales. Se presenta un único archivo electrónico «UNICO» con la declaración responsable del Anexo I y la proposición económica del Anexo II. Hay que estar inscrito en el ROLECE. Pliego y anuncio coinciden y manda la fecha del anuncio.

**Fuentes:** PCAP cláusulas 1.1–1.3 (objeto, calificación como mixto, sin lotes, CPV), 2 (procedimiento, tramitación anticipada, criterio único, vigencia desde el 1/2/2027), 4 (presupuesto, desglose y valor estimado), 6 (sin revisión de precios), 7 (duración sin prórroga), 8 (ROLECE y solvencia), 9.2–9.4 (presentación y archivo único), 10 (criterio y fórmula), 12 (anormalidad), 21.1 (pago y facturación). PPT apartados 2 (objeto), 3 (programas, plazo de entrega y técnico de soporte), 4 (presupuesto y fases de facturación), 6 (corrección de defectos), 8 (duración).
**Notas:**
- Incoherencias internas: la necesidad del PCAP (cl. 1.1) habla de «tres licencias de software Autodesk AutoCAD», pero el objeto son 3 licencias de la AEC Collection. El PPT (apdo. 4) dice «tres suscripciones por tres meses», frente a los «tres años» del PCAP. El PCAP cl. 4 cita «la Ley 9/2007» por la 9/2017.
- Inicio: el PCAP cl. 7 cuenta los 36 meses «desde la formalización»; el PPT y el PCAP cl. 2 fijan del 1/2/2027 al 31/1/2030.
- Solvencia según el PCAP cl. 8 y el feed: volumen anual de negocios de al menos 33.600 € y suministros similares en los últimos 3 años. Garantía definitiva del 5 % del precio de adjudicación sin IVA.
- El feed coincide con el pliego en los importes, el valor estimado, los 3 años, el criterio único (100) y el procedimiento abierto simplificado (código 9).

---

### 14. Renovación de licencias BIMcollab (Zoom Pro y Nexus) para el AMB
- **Expediente:** 914787/26
- **Órgano de contratación:** Àrea Metropolitana de Barcelona (AMB)
- **Título oficial:** «Subministrament per la subscripció de llicències de programari BIMcollab» (encabezado del PCAP: «Plec de clàusules administratives particulars del contracte de subministrament per la subscripció de llicències de programari BIMcollab»)
- **Enlace:** https://contractaciopublica.cat/ca/detall-publicacio/570d7a9a-2ec6-4a26-89d0-4990beadccff/300948704
- **Tipo / procedimiento:** Suministro (contrato administrativo, art. 16 LCSP). Procedimiento abierto simplificado abreviado (arts. 131 y 159.6 LCSP). CPV 48000000-8.

**Qué piden.** Suministro de las suscripciones de licencias de BIMcollab Zoom Pro (2 licencias concurrentes o flotantes) y BIMcollab Nexus Premium Plan (50 usuarios) durante 36 meses, para los técnicos BIM del AMB (detección de colisiones, gestión de incidencias en formato BCF y conexión con Nexus). Solvencia técnica: ser distribuidor autorizado de BIMcollab con certificado emitido por KUBUS B.V. La entrega se hace en la sede del AMB.

**Cuánto pagan.**
- Presupuesto base de licitación sin IVA: 32.793,00 € · con IVA: 39.679,53 € (IVA 21 %, 6.886,53 €)
- Valor estimado: 32.793,00 € (IVA excluido). El PCAP dice que incluye la duración total y las «eventuals modificacions i pròrrogues», pero no se prevén prórrogas, así que coincide con el presupuesto base.
- Duración: 3 años (36 meses según el PPT) · Prórrogas: no hay («El contracte no preveu cap pròrroga»)
- Forma de pago: una factura por cada una de las tres anualidades, tras la conformidad del responsable del contrato y una vez verificado el suministro de las licencias. Factura electrónica (amb.cat/factura-electronica o buzón eFACT), presentada en un máximo de 2 días naturales desde la entrega y acompañada del certificado tributario (modelo 01C). Pago en los plazos del art. 216 LCSP. Consignación: 13.226,51 € con IVA por año (2027, 2028 y 2029).
- Lotes: No consta en el pliego (no hay división en lotes).

**Baremo.**
| Criterio | Puntos | Cómo se calcula |
|---|---|---|
| Importe total (IVA excluido) del suministro de las suscripciones BIMcollab | 100 | Proporcionalidad: la oferta de importe mínimo saca 100 puntos, la que iguala el importe de referencia saca 0 y la que lo supera queda excluida |
| **Total** | 100 | |

- **Fórmula del precio:** el PCAP (cl. 10) dice que la puntuación económica (Pot) se obtiene «per la següent fórmula i condicionats», pero la fórmula no aparece en el texto (seguramente es una imagen). Solo constan las condiciones: importe total mínimo = 100 puntos; importe igual al importe de referencia del expediente = 0 puntos; importe superior = exclusión. La fórmula exacta no consta en el texto del pliego.
- **Baja temeraria / oferta anormalmente baja:** art. 149 LCSP, con los parámetros del art. 85 RGLCAP (sin porcentajes propios en el PCAP).

**Cierre.** El pliego no da fecha: remite a «la forma, el termini i el lloc indicats a l'anunci» (cl. 11.3). Según el feed/anuncio, el plazo acaba el 09/12/2026 a las 14:00. Se presenta un único sobre («Sobre únic») de forma electrónica con la herramienta Sobre Digital, integrada en la Plataforma de Serveis de Contractació Pública (PSCP) de la Generalitat (perfil del AMB). Manda la fecha del anuncio, porque el pliego no fija otra.

**Fuentes:** PCAP cl. 1 (objeto), 4.6 (solvencia), 5.1–5.4 (presupuesto y valor estimado), 7 (consignación), 8 (duración), 9 (procedimiento), 10 (criterios y anormalidad), 11.3–11.6 (presentación y sobre único), 23 (pago). PPT apartados 2 (antecedentes), 3 (objeto) y 4 (duración).
**Notas:**
- El PPT lleva el número «Exp. 914778/2026», no 914787/26 como el PCAP y el anuncio. Parece una errata.
- El PPT dice que el mantenimiento vigente vale «fins el mes d'octubre de 2024», una fecha incoherente con un contrato que se paga en 2027–2029. Probablemente es texto reutilizado.
- Hay tablas o fórmulas que no están en el texto: la fórmula de la cl. 10 y el desglose de precios de mercado del PBL (cl. 5.4).
- La cl. 10 menciona los productos «especificats al 2n punt d'aquest document», pero el detalle está en el apartado 3 del PPT.
- La adjudicación queda sujeta a la aprobación definitiva del presupuesto de 2027 (condición suspensiva).
- Es un criterio único, automático, solo por precio.
- Los datos del feed (32.793 € sin IVA, valor estimado 32.793 €, 3 años) coinciden con el pliego.

---

### 15. Renovación de suscripciones de licencias Red Hat (CCMA)
- **Expediente:** 2611MS04
- **Órgano de contratación:** Corporació Catalana de Mitjans Audiovisuals, SA (CCMA, SA)
- **Título oficial:** «Contractació del subministrament de la subscripció de llicències de RedHat» (literal, en catalán)
- **Enlace:** https://contractaciopublica.cat/ca/detall-publicacio/4f2c6e23-791f-4bcb-abf9-fda32fbc0089/300947898
- **Tipo / procedimiento:** Suministro (CPV 48700000-5, utilidades de paquetes de software). Tramitación ordinaria; procedimiento «obert més simplificat» (abierto simplificado abreviado/sumario).

**Qué piden.** Renovar por un año más las suscripciones de licencias Red Hat que la CCMA tiene en mantenimiento hasta el 14/01/2027: 17 suscripciones Red Hat Enterprise Linux Server, Standard (Physical or Virtual Nodes) (contratos Red Hat 10873746, 11254033, 11554391, 12107402, 11545969, 14503223 y 12936324) y 1 suscripción Red Hat JBoss Enterprise Application Platform, 16-Core Standard (contrato 11532231). La oferta se presenta con precio por unidad y total por producto.

**Cuánto pagan.**
- Presupuesto base de licitación sin IVA: 22.000,00 € · con IVA: 26.620,00 € (IVA 21 %). Desglose: costes directos 17.600,00 €, costes indirectos 3.080,00 €, beneficio industrial (6 %) 1.320,00 €.
- Valor estimado: 22.000,00 € sin IVA (según el pliego incluye el periodo inicial más posibles prórrogas, pero no hay prórrogas; no hay modificaciones previstas).
- Duración: 1 año (cuenta desde lo que estipule el contrato o, si no, desde la formalización) · Prórrogas: no.
- Forma de pago: transferencia bancaria el día 30 del mes siguiente a la fecha de factura; la factura debe fecharse como máximo el día 30 del mes de ejecución y llegar antes del día 5 del mes siguiente. Factura electrónica (e.FACT), firma avanzada y número de pedido obligatorios. Sin condiciones especiales de pago.
- Lotes: no.

**Baremo.**
| Criterio | Puntos | Cómo se calcula |
|---|---|---|
| Precio (oferta económica) | 100 | Automático: P = N·(Om/Ov) |
| **Total** | 100 | |

- **Fórmula del precio:** P = N·(Om/Ov), donde P = puntuación resultante, N = puntuación máxima (100), Om = oferta más económica, Ov = precio de la oferta que se puntúa. Oferta en blanco = importe máximo de licitación; oferta a coste 0 = se considera valor 1; superar el importe máximo = exclusión.
- **Baja temeraria / oferta anormalmente baja:** según art. 149 LCSP, se considera anormal o desproporcionada la oferta cuyo precio sea un 20 % inferior a la media de las ofertas presentadas. La Mesa pide un informe justificativo (plazo máximo 5 días hábiles) y puede excluirla.

**Cierre.** Hasta las 13:00:59 h del 9 de diciembre de 2026 (a partir de las 13:01:00 se considera extemporánea); coincide con el feed (2026-12-09 13:00:59). Presentación exclusivamente telemática por Sobre Digital en la Plataforma de Serveis de Contractació Pública de la Generalitat, perfil de la CCMA (https://contractaciopublica.gencat.cat/ecofin_pscp/AppJava/perfil/CCMASA), en un único archivo. Consultas hasta el 4/12/2026.

**Fuentes:** PCAP cláusulas 9.1, 9.4, 11.3 y 16.1; Quadre de característiques apartados A, B1, B2, C, D, F, H, I, J, K, M; Annex 2 (modelo de oferta); PPT apartados 1 y 2.
**Notas:** Criterio único de precio, 100 % automático. Incoherencias menores del pliego: el apartado H remite al modelo de oferta «Annex 4», pero el modelo es el Annex 2; la cláusula 2.1 habla de «prestació dels serveis» aunque es un suministro; el VE dice incluir prórrogas que no existen. Se constituye Mesa de contratación (apartado G) pese a ser procedimiento simplificado. Solvencia: «No aplica»; sin garantía definitiva, sin revisión de precios ni penalidades.

## Casos frontera (revisados y no incluidos)

- **LIC_000014/2026** · Consejería Delegada de Servicios Informáticos Local de Menorca, S.A. · Subministrament d´equipament informàtic i llicència d´Autocad LT. · 15.185,56 € → Sobre todo hardware; incluye una licencia de AutoCAD LT. [anuncio](https://contrataciondelestado.es/wps/poc?uri=deeplink:detalle_licitacion&idEvl=xpSApMdhJMvN3k3tjedSGw%3D%3D)
- **S-04790-2026** · Compras de la Corporación de Radio y Televisión Española S.A. · Londres - Linea Internet Fibra y Firewall Protección de Red · 2.434,30 € → Línea de internet de fibra y firewall (conectividad, no software). [anuncio](https://contrataciondelestado.es/wps/poc?uri=deeplink:detalle_licitacion&idEvl=q7FNF4boseO7JOCXkOhcDg%3D%3D)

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
