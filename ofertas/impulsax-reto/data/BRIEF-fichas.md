# Instrucciones: ficha de una licitación a partir de sus pliegos

Contexto: es un reto técnico de selección. Por cada licitación publicada el 24/11/2026 hay que sacar 4 bloques directamente de los pliegos (PCAP = cláusulas administrativas, PPT = prescripciones técnicas). Comprobarán el resultado contra la realidad, así que **la precisión importa más que la redacción**. Si un dato no está en el pliego, escribe «No consta en el pliego». Nunca lo inventes ni lo deduzcas.

Los pliegos están en `F:\portfolio\ofertas\impulsax-reto\data\pliegos\<carpeta>\`, cada uno como PDF y con su texto ya extraído en `.txt` (pdftotext -layout). Lee los `.txt` con Grep o Read por partes; son largos. Busca, por ejemplo: presupuesto/pressupost/aurrekontu, IVA/IVE, durada/duración, pròrroga/prórroga, pagament/pago/factura, criteris/criterios, fórmula, puntuació/puntos, anormal/desproporcionada/temerària, termini/plazo/presentació, Sobre/sobre digital, PSCP/Sobre Digital/Plataforma. Muchos pliegos de Cataluña están en catalán y algunos de Euskadi son bilingües: **redacta la ficha en castellano**.

Escribe la ficha en `F:\portfolio\ofertas\impulsax-reto\data\fichas\<carpeta>.md` con exactamente esta estructura:

```
### <Título corto en castellano>
- **Expediente:** …
- **Órgano de contratación:** …
- **Título oficial:** … (literal, en su idioma)
- **Enlace:** <url del anuncio>
- **Tipo / procedimiento:** (servicios o suministro; abierto simplificado, etc., según el PCAP)

**Qué piden.** 3-4 líneas: objeto y trabajos concretos.

**Cuánto pagan.**
- Presupuesto base de licitación sin IVA: … € · con IVA: … € (IVA …%)
- Valor estimado: … € (indica qué incluye: prórrogas, modificaciones…)
- Duración: … · Prórrogas: …
- Forma de pago: … (mensual, a la entrega, factura electrónica, plazo…)
- Lotes: … (si los hay)

**Baremo.**
| Criterio | Puntos | Cómo se calcula |
|---|---|---|
| … | … | … |
| **Total** | 100 | |

- **Fórmula del precio:** (literal o reescrita con fidelidad, con su notación)
- **Baja temeraria / oferta anormalmente baja:** (criterio exacto: % sobre la media, unidades porcentuales, art. 149 LCSP / art. 85 RGLCAP, etc.)

**Cierre.** Fecha y hora exactas de fin de presentación y dónde se presenta (PSCP/Sobre Digital de la Generalitat, Plataforma de Contratación del Estado, eLizitazioa de Euskadi…). Si la fecha del pliego no coincide con la del anuncio, da las dos y di cuál prevalece.

**Fuentes:** PCAP cláusula/apartado X, PPT apartado Y (para poder verificarlo).
**Notas:** solo si hay algo raro (incoherencias entre anuncio y pliego, criterios automáticos frente a juicio de valor, etc.).
```

Datos que ya vienen del feed oficial (úsalos y contrástalos con el pliego; si el pliego dice otra cosa, manda el pliego y anótalo en Notas): están al inicio del encargo.

Al terminar, responde solo con: la ruta de cada ficha escrita y una línea por ficha con cualquier dato que no hayas podido confirmar.
