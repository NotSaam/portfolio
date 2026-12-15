"""Descarga en paralelo las páginas numeradas del feed PLACSP (patrón _<snapshot>_K.atom)."""
import os, re, sys, urllib.request, concurrent.futures as cf
BASE = "https://contrataciondelestado.es/sindicacion/sindicacion_643/licitacionesPerfilesContratanteCompleto3_20261130_201526_{}.atom"
UA = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/130.0 Safari/537.36"
out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "data", "live_placsp")
def get(k):
    path = os.path.join(out, f"p{k+1:03d}.atom")  # p001 = _1 ... (p000 = feed raíz)
    if os.path.exists(path) and os.path.getsize(path) > 1000:
        s = open(path, encoding="utf-8", errors="replace").read()
    else:
        for _ in range(4):
            try:
                s = urllib.request.urlopen(urllib.request.Request(BASE.format(k), headers={"User-Agent": UA}), timeout=300).read().decode("utf-8", "replace"); break
            except Exception as e: s = ""; err = e
        if not s: return k, "ERR"
        open(path, "w", encoding="utf-8").write(s)
    f = re.findall(r"<entry>.*?<updated>([^<]+)</updated>", s, re.S)
    return k, (min(f)[:16] if f else "vacio")
a, b = int(sys.argv[1]), int(sys.argv[2])
with cf.ThreadPoolExecutor(10) as ex:
    for k, r in ex.map(get, range(a, b)):
        print(k, r, flush=True)
