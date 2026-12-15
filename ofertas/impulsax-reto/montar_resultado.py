"""Monta resultado-reto-licitaciones-2026-11-24.md a partir de candidatas.json y las fichas."""
import json, os, re

BASE = os.path.dirname(os.path.abspath(__file__))
cands = {d["expediente"]: d for d in json.load(open(os.path.join(BASE, "data", "candidatas.json"), encoding="utf-8"))}
# Corrección verificada en la ficha oficial: en el feed agregado de Galicia el «sin IVA» trae el importe CON IVA
cands["PcPG/2026/829652"]["sin_iva"] = "24000"

# Selección final tras la revisión manual (orden: servicios de desarrollo/IA primero, luego software y licencias)
SELECCION = [
    ("CONMIX-0310/2026", "IA / desarrollo"),
    ("006_26001719", "Web"),
    ("PR-2027-50", "IA / datos"),
    ("300/2026/00590", "Plataforma web"),
    ("2026-065", "SaaS"),
    ("8004330008-2026-0011604", "SaaS"),
    ("2026000129/SERV/HAC", "Mantenimiento de software"),
    ("962/2026", "Mantenimiento de software"),
    ("310/26", "Licencias + soporte"),
    ("2026/CO_SSUM/0046", "Licencias + soporte"),
    ("PcPG/2026/829652", "Licencias (IA de voz)"),
    ("26/ANT/59252", "Licencias"),
    ("2026CONTRA000112", "Licencias"),
    ("914787/26", "Licencias"),
    ("2611MS04", "Licencias"),
]
DUDOSAS = [
    ("LIC_000014/2026", "Sobre todo hardware; incluye una licencia de AutoCAD LT."),
    ("S-04790-2026", "Línea de internet de fibra y firewall (conectividad, no software)."),
]

def eur(x):
    try:
        return f"{float(x):,.2f} €".replace(",", "X").replace(".", ",").replace("X", ".")
    except (TypeError, ValueError):
        return "—"

def carpeta(exp):
    return re.sub(r"[^\w.-]", "_", exp)

def plataforma(d):
    l = d["link"]
    return ("PLACSP" if "contrataciondelestado" in l else "PSCP Cataluña" if "contractaciopublica.cat" in l
            else "Euskadi" if "euskadi" in l else "Galicia" if "contratosdegalicia" in l else d["origen"])

filas, fichas = [], []
for i, (exp, cat) in enumerate(SELECCION, 1):
    d = cands[exp]
    fin = d["fin_plazo"][:16].replace("T", " ")
    filas.append(f"| {i} | {d['expediente']} | {d['organo'][:60]} | {d['titulo'][:110].strip()}… | {cat} | "
                 f"{eur(d['sin_iva'])} | {fin} | {plataforma(d)} | [anuncio]({d['link']}) |")
    f = os.path.join(BASE, "data", "fichas", carpeta(exp) + ".md")
    txt = open(f, encoding="utf-8").read().strip() if os.path.exists(f) else f"### {d['titulo']}\n\n(Ficha pendiente)"
    fichas.append(re.sub(r"^### ", f"### {i}. ", txt, count=1))

dud = []
for exp, motivo in DUDOSAS:
    d = cands.get(exp)
    if d:
        dud.append(f"- **{d['expediente']}** · {d['organo']} · {d['titulo'][:120]} · {eur(d['sin_iva'])} → {motivo} [anuncio]({d['link']})")

intro = open(os.path.join(BASE, "plantilla-intro.md"), encoding="utf-8").read()
fin_txt = open(os.path.join(BASE, "plantilla-final.md"), encoding="utf-8").read()
out = intro.replace("{{N}}", str(len(SELECCION)))
out += "\n## Resumen\n\n| # | Expediente | Órgano | Título | Tipo | PBL sin IVA | Fin de plazo | Plataforma | Enlace |\n|---|---|---|---|---|---|---|---|---|\n"
out += "\n".join(filas) + "\n\n## Fichas (datos sacados de los pliegos)\n\n" + "\n\n---\n\n".join(fichas)
out += "\n\n## Casos frontera (revisados y no incluidos)\n\n" + "\n".join(dud) + "\n\n" + fin_txt
open(os.path.join(BASE, "resultado-reto-licitaciones-2026-11-24.md"), "w", encoding="utf-8").write(out)
print("ok", len(SELECCION), "licitaciones,", sum("pendiente" in x for x in fichas), "fichas pendientes")
