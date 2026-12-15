"""Genera el vídeo explicativo del reto: diapositivas (PIL) + voz en off (SAPI, Helena es-ES) + ffmpeg.
Salida: video/reto-impulsax-voz.mp4 (con voz sintética) y video/reto-impulsax-sin-voz.mp4 (para grabar encima).
"""
import os, subprocess, wave
from PIL import Image, ImageDraw, ImageFont

D = os.path.dirname(os.path.abspath(__file__))
W, H = 1920, 1080
BG, FG, MUTED, ACC, ACC2, CODEBG = "#0f1419", "#e6edf3", "#8b98a5", "#2dd4bf", "#a78bfa", "#161b22"
F = lambda n, s: ImageFont.truetype(os.path.join("C:/Windows/Fonts", n), s)
TITLE, SUB, BODY, SMALL, MONO = F("segoeuib.ttf", 64), F("seguisb.ttf", 38), F("segoeui.ttf", 36), F("segoeui.ttf", 28), F("consola.ttf", 27)

def wrap(draw, text, font, maxw):
    out = []
    for par in text.split("\n"):
        line = ""
        for w in par.split(" "):
            t = (line + " " + w).strip()
            if draw.textlength(t, font=font) > maxw and line:
                out.append(line); line = w
            else:
                line = t
        out.append(line)
    return out

def base(n, titulo, kicker):
    im = Image.new("RGB", (W, H), BG); d = ImageDraw.Draw(im)
    d.rectangle([0, 0, W, 8], fill=ACC)
    d.text((110, 70), kicker.upper(), font=SMALL, fill=ACC)
    d.text((110, 110), titulo, font=TITLE, fill=FG)
    d.text((110, H - 70), "Reto FDE de licitaciones · Impulsax · Samuel Fuentes", font=SMALL, fill=MUTED)
    d.text((W - 200, H - 70), f"{n}/8", font=SMALL, fill=MUTED)
    return im, d

def bullets(d, items, x=110, y=240, maxw=1700, font=BODY, gap=18):
    for it in items:
        lines = wrap(d, it, font, maxw - 50)
        d.ellipse([x, y + 16, x + 14, y + 30], fill=ACC)
        for i, l in enumerate(lines):
            d.text((x + 40, y + i * (font.size + 10)), l, font=font, fill=FG)
        y += len(lines) * (font.size + 10) + gap
    return y

def code(d, lines, x, y, w, title=None):
    h = len(lines) * 36 + 50 + (40 if title else 0)
    d.rounded_rectangle([x, y, x + w, y + h], 16, fill=CODEBG, outline="#30363d", width=2)
    yy = y + 25
    if title:
        d.text((x + 25, yy), title, font=SMALL, fill=ACC2); yy += 40
    for l in lines:
        d.text((x + 25, yy), l, font=MONO, fill="#c9d1d9"); yy += 36
    return y + h

def box(d, x, y, w, h, big, small, color=ACC):
    d.rounded_rectangle([x, y, x + w, y + h], 18, fill=CODEBG, outline=color, width=3)
    bw = d.textlength(big, font=TITLE); d.text((x + (w - bw) / 2, y + 30), big, font=TITLE, fill=color)
    for i, l in enumerate(wrap(d, small, SMALL, w - 40)):
        lw = d.textlength(l, font=SMALL); d.text((x + (w - lw) / 2, y + 120 + i * 36), l, font=SMALL, fill=FG)

ESCENAS = []

# 1 Portada
def s1():
    im, d = base(1, "Licitaciones del 24/11/2026", "El reto")
    d.text((110, 210), "Desarrollo web, software e IA · menos de 70.000 € · toda España", font=SUB, fill=ACC2)
    y = bullets(d, ["Encontrar todas las licitaciones publicadas ese día que encajan.",
                    "De cada una: expediente, órgano, título y enlace.",
                    "De sus pliegos (PCAP y PPT): qué piden, cuánto pagan, baremo con fórmula del precio y baja temeraria, y cierre."], y=320)
    d.text((110, y + 40), "Herramienta principal: Claude Code (agente en terminal) + subagentes en paralelo", font=SUB, fill=ACC)
    return im
ESCENAS.append((s1, "Hola, soy Samuel Fuentes. Os explico cómo he resuelto el reto: sacar todas las licitaciones publicadas en España el 24 de noviembre de 2026 relacionadas con desarrollo web, software e inteligencia artificial, por debajo de 70.000 euros, y extraer de sus pliegos qué piden, cuánto pagan, el baremo y el cierre. La herramienta principal ha sido Claude Code, con varios subagentes trabajando en paralelo."))

# 2 Fuente de datos
def s2():
    im, d = base(2, "Fuente: datos abiertos oficiales", "Paso 1 · Descarga")
    box(d, 110, 230, 800, 230, "PLACSP", "Feed ATOM / CODICE de la Plataforma de Contratación del Sector Público")
    box(d, 1010, 230, 800, 230, "Autonómicas", "Feed de plataformas agregadas: Cataluña, Euskadi, Galicia, Andalucía, Madrid…", ACC2)
    y = bullets(d, ["Nada de raspar el buscador web: los mismos datos, estructurados y estables.",
                    "Volcado de noviembre: 122 ficheros, ~1,8 GB de XML.",
                    "Incidencia real: con descargas en paralelo el cortafuegos de la PLACSP bloqueó la IP → descarga secuencial, con pausas y reintentos (fetch_feed.py)."], y=510)
    return im
ESCENAS.append((s2, "Lo primero fue elegir bien la fuente. En lugar de raspar el buscador web, usé los datos abiertos oficiales. La Plataforma de Contratación del Sector Público publica todas sus licitaciones como feeds ATOM en formato CODICE, y tiene otro feed con las plataformas autonómicas agregadas, como Cataluña, Euskadi o Galicia. Descargué el volcado de noviembre: ciento veintidós ficheros, casi dos gigas de XML. Una incidencia real: al lanzar descargas en paralelo, el cortafuegos de la plataforma bloqueó mi IP, así que pasé a una descarga secuencial, con pausas y reintentos."))

# 3 Parseo y fecha
def s3():
    im, d = base(3, "Parseo y filtro por fecha", "Paso 2 · parse_feed.py")
    y = bullets(d, ["Por cada entrada: expediente, órgano, CPV (también de los lotes), importes, plazo, publicaciones y enlaces a los pliegos.",
                    "~30.300 expedientes distintos con actividad en noviembre."], y=230)
    code(d, ['# «Publicada el 24/11» = PRIMERA publicación del anuncio (DOC_CN)',
             '# Euskadi republica el anuncio con cada corrección:',
             '# sin esto se cuelan expedientes de semanas antes (35 → 17)',
             'pub_lic = sorted(p[2] for p in d["publicaciones"] if p[0] == "DOC_CN")',
             'if not pub_lic or pub_lic[0] != FECHA:',
             '    continue'], 110, y + 30, 1700, "La trampa de la fecha")
    return im
ESCENAS.append((s3, "Con un script en Python parseo cada entrada del feed: expediente, órgano, códigos CPV, importes, plazos, publicaciones y enlaces a los pliegos. En total, unos treinta mil trescientos expedientes con actividad en noviembre. El primer filtro es la fecha, y aquí había una trampa: en Euskadi un mismo anuncio se vuelve a publicar cada vez que se corrige, así que si filtras por cualquier publicación de ese día se te cuelan expedientes de semanas antes. Por eso me quedo solo con los que tienen su primera publicación del anuncio de licitación el 24 de noviembre."))

# 4 Embudo
def s4():
    im, d = base(4, "Filtro por tema e importe", "Paso 3 · El embudo")
    etapas = [("~850", "licitaciones publicadas el 24/11"), ("45", "CPV 72/48 o palabras clave"), ("21", "PBL sin IVA < 70.000 €"), ("15", "tras revisión manual")]
    x = 110
    for i, (n, t) in enumerate(etapas):
        box(d, x, 250, 390, 230, n, t, ACC if i < 3 else ACC2); x += 430
    bullets(d, ["Tema: CPV 72 (servicios TI) y 48 (software), del expediente o de sus lotes, + palabras clave: web, software, aplicación, plataforma, IA, chatbot, SaaS, licencias…",
                "Fuera falsos positivos: plataformas elevadoras, licencias de uso de una caseta, megafonía…",
                "Control: filtro amplio (informática, digital, sistema…) sobre todo el día → no aparece nada relevante que faltara."], y=540)
    return im
ESCENAS.append((s4, "Después filtro por tema: códigos CPV de servicios informáticos y de software, el 72 y el 48, tanto del expediente como de sus lotes, y palabras clave en el título. Ese día se publicaron unas ochocientas cincuenta licitaciones. Cuarenta y cinco pasaron el filtro temático, veintiuna estaban por debajo de 70.000 euros sin IVA, y tras revisarlas una a una quedaron quince. Quité falsos positivos como plataformas elevadoras o la licencia de uso de una caseta. Y como control, pasé un filtro mucho más amplio sobre todas las del día para comprobar que no se me escapaba nada sin CPV informático."))

# 5 Pliegos y subagentes
def s5():
    im, d = base(5, "Lectura de pliegos con subagentes", "Paso 4 · get_pliegos.py")
    y = bullets(d, ["Descarga de PCAP y PPT desde los enlaces del propio feed y extracción de texto con pdftotext.",
                    "Cinco subagentes de Claude en paralelo, 2–4 licitaciones cada uno, con la misma plantilla:"], y=230)
    code(d, ["Qué piden      → objeto y trabajos en 3-4 líneas",
             "Cuánto pagan   → PBL sin/con IVA, valor estimado, duración, prórrogas, pago",
             "Baremo         → criterio | puntos | cálculo + fórmula del precio + baja temeraria",
             "Cierre         → fecha y hora exactas y dónde se presenta",
             "Regla          → «Si no está en el pliego, se dice. No se inventa.»  + cláusula de origen"], 110, y + 20, 1700)
    return im
ESCENAS.append((s5, "Para cada licitación descargo el pliego administrativo y el técnico desde los enlaces que trae el propio feed, y extraigo el texto con pdftotext. Después reparto la lectura entre cinco subagentes de Claude en paralelo, con una plantilla fija: qué piden, cuánto pagan, el baremo con la fórmula del precio y la baja temeraria, y el cierre. La regla más importante es que si un dato no está en el pliego, se dice, y no se inventa. Cada ficha cita la cláusula de la que sale cada dato, para poder verificarlo."))

# 6 Ejemplo Reus
def s6():
    im, d = base(6, "Ejemplo: Ajuntament de Reus", "Una ficha")
    d.text((110, 215), "Digitalización con IA del archivo de RRHH + chatbot laboral · CONMIX-0310/2026", font=SUB, fill=ACC2)
    bullets(d, ["28.181,76 € sin IVA (34.099,93 € con IVA) · 6 meses de suministro + 1 año de soporte",
                "Cierre: 09/12/2026 · sobre electrónico (eLicita) desde la PSCP de la Generalitat"], y=290)
    code(d, ["Precio sistema de digitalización ........ 67 pts",
             "Precio chatbot ........................... 13 pts",
             "Precio soporte y nube .................... 20 pts",
             "",
             "Pi = Pmax × (IMax − Ov) / (IMax − Om)",
             "Baja temeraria: unidades porcentuales según nº de licitadores (art. 149 LCSP)"], 110, 460, 1700, "Baremo (todo automático)")
    return im
ESCENAS.append((s6, "Un ejemplo: el Ayuntamiento de Reus licita un sistema de digitalización con inteligencia artificial de su archivo de recursos humanos, más un chatbot para el portal del empleado, por veintiocho mil ciento ochenta y un euros sin IVA. Todo se valora por precio, con sesenta y siete, trece y veinte puntos, y una fórmula proporcional a la baja. La baja temeraria se mide en unidades porcentuales según el número de licitadores, y la oferta se presenta en sobre electrónico antes del 9 de diciembre."))

# 7 Resultado
def s7():
    im, d = base(7, "Resultado: 15 licitaciones", "Entrega")
    y = bullets(d, ["Tabla resumen + ficha completa de cada una, con la cláusula de origen de cada dato.",
                    "Lo más cercano al puesto: IA y chatbot (Reus), oficina técnica web (Institut de Cultura de Barcelona), anonimización documental (Generalitat), plataforma de clubs de lectura (Madrid), dos SaaS (Calvià, Diputació de Tarragona)."], y=230)
    d.text((110, y + 20), "Lo que no se pudo verificar, documentado:", font=SUB, fill=ACC2)
    bullets(d, ["Pliegos que no fijan la hora de cierre y remiten al anuncio → se usa el anuncio oficial.",
                "Fórmulas del precio que venían como imagen dentro del PDF.",
                "Galicia: los pliegos están tras un reCAPTCHA → no se automatiza; ficha con los datos oficiales."], y=y + 90)
    return im
ESCENAS.append((s7, "El resultado son quince licitaciones, con una tabla resumen y la ficha completa de cada una. Las más cercanas a este puesto son el sistema con inteligencia artificial y chatbot de Reus, la oficina técnica de proyectos web del Institut de Cultura de Barcelona, la anonimización de documentos de la Generalitat, la plataforma de clubs de lectura de Madrid y dos aplicaciones SaaS. También dejo documentado lo que no se pudo verificar: pliegos que no fijan la hora de cierre y remiten al anuncio, fórmulas de precio que venían como imagen, y Galicia, cuyos pliegos están detrás de un captcha que no he automatizado."))

# 8 Automatización
def s8():
    im, d = base(8, "Cómo lo dejaría funcionando cada día", "Siguiente paso")
    x = 110
    for t, s in [("1 · Ingesta", "Cron diario · feeds incrementales · Postgres por expediente"),
                 ("2 · Filtro", "Reglas (CPV, importe, zona) + LLM solo para dudosos"),
                 ("3 · Pliegos", "Extracción con esquema JSON, citas literales y validaciones"),
                 ("4 · Aviso", "Correo/Slack diario + panel de plazos y estado")]:
        d.rounded_rectangle([x, 240, x + 400, 520], 18, fill=CODEBG, outline=ACC, width=3)
        d.text((x + 25, 265), t, font=SUB, fill=ACC)
        for i, l in enumerate(wrap(d, s, SMALL, 350)):
            d.text((x + 25, 330 + i * 38), l, font=SMALL, fill=FG)
        x += 430
    bullets(d, ["Como SaaS: cada empresa define sus CPV, territorio y solvencia; el sistema puntúa el encaje y prepara borradores (DEUC, memoria técnica).",
                "Plataformas que no se agregan (o con documentos tras captcha): conectores aparte detrás de la misma interfaz."], y=590)
    return im
ESCENAS.append((s8, "Para dejarlo funcionando solo, haría una tarea diaria que descargue los feeds de forma incremental y guarde cada expediente en Postgres. Después, un filtro por reglas, con un modelo de lenguaje solo para los casos dudosos; una extracción estructurada de los pliegos, con citas literales y validaciones automáticas; y un aviso diario por correo o Slack. Como producto SaaS, cada empresa definiría sus CPV, su territorio y su solvencia, y el sistema puntuaría el encaje de cada licitación. Gracias por la oportunidad. Me ha gustado mucho el reto."))

def tts(texto, wav):
    import asyncio, edge_tts
    mp3 = wav[:-4] + ".mp3"
    asyncio.run(edge_tts.Communicate(texto, "es-ES-AlvaroNeural", rate="+15%").save(mp3))
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", mp3, "-ar", "44100", "-ac", "1", wav], check=True)
    with wave.open(wav) as w:
        return w.getnframes() / w.getframerate()

segs_voz, segs_mudo = [], []
for i, (fn, texto) in enumerate(ESCENAS, 1):
    png, wav = os.path.join(D, f"s{i}.png"), os.path.join(D, f"s{i}.wav")
    fn().save(png)
    dur = tts(texto, wav) + 0.5
    for con_voz, lista in ((True, segs_voz), (False, segs_mudo)):
        out = os.path.join(D, f"s{i}_{'v' if con_voz else 'm'}.mp4")
        cmd = ["ffmpeg", "-y", "-loglevel", "error", "-loop", "1", "-i", png]
        cmd += (["-i", wav, "-af", "apad=pad_dur=0.5"] if con_voz else ["-f", "lavfi", "-i", "anullsrc=r=22050:cl=mono"])
        cmd += ["-t", f"{dur:.2f}", "-c:v", "libx264", "-tune", "stillimage", "-pix_fmt", "yuv420p", "-r", "25",
                "-c:a", "aac", "-ar", "44100", "-ac", "1", out]
        subprocess.run(cmd, check=True); lista.append(out)
    print(f"escena {i}: {dur:.1f} s", flush=True)

for nombre, lista in (("reto-impulsax-voz.mp4", segs_voz), ("reto-impulsax-sin-voz.mp4", segs_mudo)):
    lst = os.path.join(D, nombre + ".txt")
    open(lst, "w").write("".join(f"file '{p}'\n".replace("\\", "/") for p in lista))
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", lst, "-c", "copy", os.path.join(D, nombre)], check=True)
    print("ok", nombre)
