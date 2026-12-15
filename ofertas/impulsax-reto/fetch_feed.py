"""Recorre hacia atrás el feed ATOM de la Plataforma de Contratación del Sector Público
(y opcionalmente el de plataformas autonómicas agregadas) hasta pasar una fecha de corte.
Guarda cada página en data/<nombre>/pNNN.atom.

Uso: python fetch_feed.py placsp|agreg 2026-11-23
"""
import os, re, sys, time, urllib.request

FEEDS = {
    "placsp": "https://contrataciondelestado.es/sindicacion/sindicacion_643/licitacionesPerfilesContratanteCompleto3.atom",
    "agreg": "https://contrataciondelestado.es/sindicacion/sindicacion_1044/PlataformasAgregadasSinMenores.atom",
}
UA = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/130.0 Safari/537.36"

name, cutoff = sys.argv[1], sys.argv[2]
out = os.path.join(os.path.dirname(__file__), "data", "live_" + name)
os.makedirs(out, exist_ok=True)
url, n = FEEDS[name], 0
while url:
    path = os.path.join(out, f"p{n:03d}.atom")
    if os.path.exists(path) and os.path.getsize(path) < 2000:
        os.remove(path)
    if not os.path.exists(path):
        for intento in range(8):
            try:
                req = urllib.request.Request(url, headers={"User-Agent": UA})
                data = urllib.request.urlopen(req, timeout=300).read()
                if len(data) < 2000:  # página de bloqueo del WAF: esperar y reintentar
                    raise RuntimeError("bloqueo WAF (%d bytes)" % len(data))
                break
            except Exception as e:
                print("reintento", n, e, flush=True); time.sleep(90)
        else:
            sys.exit("fallo descargando " + url)
        open(path, "wb").write(data)
    s = open(path, encoding="utf-8", errors="replace").read()
    fechas = re.findall(r"<entry>.*?<updated>([^<]+)</updated>", s, re.S)
    oldest = min(fechas) if fechas else ""
    print(n, len(fechas), oldest[:19], flush=True)
    if oldest and oldest[:10] < cutoff:
        break
    m = re.search(r'<link href="([^"]+)" rel="next"', s)
    url = m.group(1).replace("&amp;", "&") if m else None
    n += 1
    time.sleep(3)
print("FIN", n)
