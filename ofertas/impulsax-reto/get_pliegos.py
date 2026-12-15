"""Descarga PCAP y PPT de las licitaciones candidatas (< límite) y extrae su texto con pdftotext.
Uso: python get_pliegos.py [solo_origen]   (p. ej. «Agregadas» para no tocar la PLACSP)
"""
import json, os, re, subprocess, sys, time, urllib.request

BASE = os.path.dirname(os.path.abspath(__file__))
UA = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/130.0 Safari/537.36"
solo = sys.argv[1] if len(sys.argv) > 1 else ""
exps = sys.argv[2].split(",") if len(sys.argv) > 2 else None  # lista opcional de expedientes
cands = [d for d in json.load(open(os.path.join(BASE, "data", "candidatas.json"), encoding="utf-8"))
         if "descarte" not in d and solo in d["origen"] and (exps is None or d["expediente"] in exps)]
for d in cands:
    carpeta = os.path.join(BASE, "data", "pliegos", re.sub(r"[^\w.-]", "_", d["expediente"]))
    os.makedirs(carpeta, exist_ok=True)
    for doc in d["docs"]:
        if doc["tipo"] not in ("PCAP", "PPT") or not doc["url"]:
            continue
        nombre = doc["tipo"] + "_" + re.sub(r"[^\w.-]", "_", doc["nombre"])[:80]
        if not nombre.lower().endswith(".pdf"):
            nombre += ".pdf"
        ruta = os.path.join(carpeta, nombre)
        if not (os.path.exists(ruta) and os.path.getsize(ruta) > 5000):
            try:
                data = urllib.request.urlopen(urllib.request.Request(doc["url"], headers={"User-Agent": UA}), timeout=180).read()
            except Exception as e:
                print("ERROR", d["expediente"], doc["tipo"], e); continue
            if not data.startswith(b"%PDF"):
                print("NO-PDF", d["expediente"], doc["tipo"], len(data), data[:80]); continue
            open(ruta, "wb").write(data)
            time.sleep(2)
        txt = ruta[:-4] + ".txt"
        if not os.path.exists(txt):
            subprocess.run(["pdftotext", "-layout", ruta, txt])
        print("OK", d["expediente"], doc["tipo"], os.path.getsize(ruta), os.path.getsize(txt) if os.path.exists(txt) else 0)
