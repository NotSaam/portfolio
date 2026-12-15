# Guion del vídeo (2–4 min) · Reto Impulsax

Graba la pantalla con la voz en off: OBS, o Win+Alt+R con la barra de juego de Windows. Que se vea la carpeta `F:\portfolio\ofertas\impulsax-reto`, la terminal y el resultado. Habla con naturalidad; no hace falta leerlo palabra por palabra.

## 0:00 – 0:20 · Qué pedía el reto
«Hola, soy Samuel. El reto era sacar todas las licitaciones publicadas en España el 24 de noviembre relacionadas con desarrollo web, software e IA, de menos de 70.000 €, y de cada una extraer de los pliegos qué piden, cuánto pagan, el baremo y el cierre. Lo he hecho con Claude Code; os enseño el proceso.»

## 0:20 – 1:10 · Cómo obtuve los datos (enseña `fetch_feed.py` y la carpeta `data/`)
- «En vez de raspar el buscador web, fui a los **datos abiertos oficiales**. La Plataforma de Contratación del Sector Público publica todo en feeds ATOM con formato CODICE, y hay un segundo feed con las plataformas autonómicas agregadas: Cataluña, Euskadi, Galicia, Andalucía, Madrid…»
- «El de las autonómicas lo bajé como volcado mensual en ZIP. El estatal lo recorrí página a página hacia atrás siguiendo los enlaces "next" hasta pasar el 24.»
- «Un detalle: la plataforma tiene un cortafuegos que te bloquea si haces muchas peticiones en paralelo. Me pasó y tuve que bajar el ritmo: secuencial, con pausas y reintentos.» (Es verdad y queda bien: enseña que lo has peleado.)

## 1:10 – 1:50 · Cómo filtré (enseña `parse_feed.py`)
- «Parseo el XML y me quedo con las que tienen el **anuncio de licitación publicado por primera vez el 24/11**. Ojo, porque en Euskadi un mismo expediente se republica varias veces al corregirlo; si no miras la primera publicación, te salen expedientes de semanas antes.»
- «Para el tema filtro por CPV (72 son servicios TI y 48 software) más palabras clave en el título, y luego reviso a mano los dudosos: fuera iluminación, vehículos…»
- «El importe lo filtro por el presupuesto base sin IVA por debajo de 70.000 €; el valor estimado y el importe con IVA los dejo en el resultado.»

## 1:50 – 2:40 · Cómo saqué los pliegos (enseña `get_pliegos.py` y una ficha)
- «Cada entrada del feed trae los enlaces al PCAP y al PPT. Los descargo, extraigo el texto con pdftotext y reparto la lectura entre varios subagentes de Claude, uno por grupo de licitaciones. Les doy una plantilla fija: qué piden, cuánto pagan, baremo con la fórmula del precio y la baja temeraria, y cierre, siempre con la cláusula de origen.»
- «Les obligo a escribir "no consta en el pliego" en lugar de inventar. Por ejemplo, muchos pliegos no ponen la hora de cierre y remiten al anuncio, y una fórmula del precio venía como imagen; eso lo marco.»
- Enseña una ficha, por ejemplo la de Reus (digitalización con IA más chatbot): precio 67+13+20 puntos, fórmula y baja temeraria por unidades porcentuales.

## 2:40 – 3:30 · Resultado y cómo lo automatizaría
- Enseña el `resultado-reto-licitaciones-2026-11-24.md`: la tabla resumen y las fichas.
- «Para dejarlo funcionando solo: una tarea diaria que baje los feeds de forma incremental, guarde el estado en Postgres, filtre por CPV y presupuesto y clasifique con un LLM los dudosos. Después extraería los pliegos con un esquema fijo y citas literales para verificarlos, y avisaría por correo o Slack. Las plataformas autonómicas que no se agregan irían como conectores aparte. Como SaaS: perfiles por empresa con sus CPV y su solvencia, y una puntuación de encaje.»
- Cierre: «Gracias por la oportunidad. Me lo he pasado bien con el reto.»
