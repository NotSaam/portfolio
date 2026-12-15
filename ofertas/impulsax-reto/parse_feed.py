"""Lee las páginas ATOM descargadas y saca las licitaciones cuyo anuncio de licitación
se publicó en la fecha pedida, relacionadas con web / software / IA y con importe < límite.
Deduplica por id de entrada (se queda con la versión más reciente).

Uso: python parse_feed.py 2026-11-24 70000
Salida: data/candidatas.json y un resumen por pantalla.
"""
import glob, json, os, re, sys
import xml.etree.ElementTree as ET

FECHA, LIMITE = sys.argv[1], float(sys.argv[2])
NS = {
    "a": "http://www.w3.org/2005/Atom",
    "cbc": "urn:dgpe:names:draft:codice:schema:xsd:CommonBasicComponents-2",
    "cac": "urn:dgpe:names:draft:codice:schema:xsd:CommonAggregateComponents-2",
    "cbc-place-ext": "urn:dgpe:names:draft:codice-place-ext:schema:xsd:CommonBasicComponents-2",
    "cac-place-ext": "urn:dgpe:names:draft:codice-place-ext:schema:xsd:CommonAggregateComponents-2",
}

# CPV de servicios/productos informáticos
CPV_PREF = ("72", "48", "7231", "7232", "73", "79342")
CPV_OK = ("72", "48")
KW = re.compile(
    r"\b(web|p[aá]gina|portal|sede electr[oó]nica|software|aplicaci[oó]n|aplicativo|app\b|plataforma|"
    r"inteligencia artificial|\bIA\b|chatbot|asistente virtual|desarrollo inform|programa inform|"
    r"sistema de informaci[oó]n|digitalizaci[oó]n|licencia|licencias|ciberseguridad|intranet|"
    r"gestor de contenidos|cms|base de datos|anal[ií]tica de datos|big data|automatizaci)",
    re.I,
)

def t(el, path):
    x = el.find(path, NS)
    return x.text.strip() if x is not None and x.text else ""

def all_t(el, path):
    return [x.text.strip() for x in el.findall(path, NS) if x is not None and x.text]

entries = {}
BASE = os.path.dirname(os.path.abspath(__file__))
FICHEROS = sorted(glob.glob(os.path.join(BASE, "data", "live_placsp", "*.atom"))) +            sorted(glob.glob(os.path.join(BASE, "data", "placsp_zip", "*.atom"))) + \
           sorted(glob.glob(os.path.join(BASE, "data", "agreg", "*.atom")))  # volcado mensual de plataformas agregadas
for f in FICHEROS:
    origen = "PLACSP" if "placsp" in f else "Agregadas (autonómicas)"
    try:
        root = ET.parse(f).getroot()
    except ET.ParseError as e:
        print("XML roto", f, e); continue
    for e in root.findall("a:entry", NS):
        eid = t(e, "a:id"); upd = t(e, "a:updated")
        if eid in entries and entries[eid]["updated"] >= upd:
            continue
        cfs = e.find("cac-place-ext:ContractFolderStatus", NS)
        if cfs is None:
            continue
        pubs = []
        for v in cfs.findall("cac-place-ext:ValidNoticeInfo", NS):
            tipo = t(v, "cbc-place-ext:NoticeTypeCode")
            for p in v.findall("cac-place-ext:AdditionalPublicationStatus", NS):
                medio = t(p, "cbc-place-ext:PublicationMediaName")
                for d in all_t(p, "cac-place-ext:AdditionalPublicationDocumentReference/cbc:IssueDate"):
                    pubs.append((tipo, medio, d))
        proj = cfs.find("cac:ProcurementProject", NS)
        docs = []
        for tag, kind in (("cac:LegalDocumentReference", "PCAP"), ("cac:TechnicalDocumentReference", "PPT"),
                          ("cac-place-ext:AdditionalDocumentReference", "Otro"),
                          ("cac-place-ext:GeneralDocument/cac-place-ext:GeneralDocumentDocumentReference", "General")):
            for d in cfs.findall(tag, NS):
                docs.append({"tipo": kind, "nombre": t(d, "cbc:ID"),
                             "url": t(d, "cac:Attachment/cac:ExternalReference/cbc:URI")})
        lots = []
        for lot in cfs.findall("cac:ProcurementProjectLot", NS):
            lots.append({"id": t(lot, "cbc:ID"), "nombre": t(lot, "cac:ProcurementProject/cbc:Name"),
                         "sin_iva": t(lot, "cac:ProcurementProject/cac:BudgetAmount/cbc:TaxExclusiveAmount"),
                         "cpv": all_t(lot, "cac:ProcurementProject/cac:RequiredCommodityClassification/cbc:ItemClassificationCode")})
        entries[eid] = {
            "origen": origen, "updated": upd, "id": eid,
            "link": (e.find("a:link", NS).get("href") if e.find("a:link", NS) is not None else ""),
            "titulo": t(e, "a:title"), "expediente": t(cfs, "cbc:ContractFolderID"),
            "estado": t(cfs, "cbc-place-ext:ContractFolderStatusCode"),
            "organo": t(cfs, "cac-place-ext:LocatedContractingParty/cac:Party/cac:PartyName/cbc:Name"),
            "tipo_contrato": t(proj, "cbc:TypeCode") if proj is not None else "",
            "cpv": all_t(proj, "cac:RequiredCommodityClassification/cbc:ItemClassificationCode") if proj is not None else [],
            "valor_estimado": t(proj, "cac:BudgetAmount/cbc:EstimatedOverallContractAmount") if proj is not None else "",
            "con_iva": t(proj, "cac:BudgetAmount/cbc:TotalAmount") if proj is not None else "",
            "sin_iva": t(proj, "cac:BudgetAmount/cbc:TaxExclusiveAmount") if proj is not None else "",
            "duracion": (t(proj, "cac:PlannedPeriod/cbc:DurationMeasure") + " " +
                         (proj.find("cac:PlannedPeriod/cbc:DurationMeasure", NS).get("unitCode", "")
                          if proj is not None and proj.find("cac:PlannedPeriod/cbc:DurationMeasure", NS) is not None else "")).strip()
                        if proj is not None else "",
            "nuts": t(proj, "cac:RealizedLocation/cbc:CountrySubentityCode") if proj is not None else "",
            "procedimiento": t(cfs, "cac:TenderingProcess/cbc:ProcedureCode"),
            "fin_plazo": (t(cfs, "cac:TenderingProcess/cac:TenderSubmissionDeadlinePeriod/cbc:EndDate") + " " +
                          t(cfs, "cac:TenderingProcess/cac:TenderSubmissionDeadlinePeriod/cbc:EndTime")).strip(),
            "presentacion": t(cfs, "cac:TenderingProcess/cbc:SubmissionMethodCode"),
            "publicaciones": pubs, "docs": docs, "lotes": lots,
        }

def num(x):
    try: return float(x)
    except: return None

res = []
for d in entries.values():
    # «publicada el día X» = primera publicación del anuncio de licitación (DOC_CN) ese día.
    # Las republicaciones por modificación/corrección (habituales en Euskadi) no cuentan.
    pub_lic = sorted(p[2] for p in d["publicaciones"] if p[0] == "DOC_CN")
    if not pub_lic or pub_lic[0] != FECHA:
        continue
    cpv_ok = any(c.startswith(CPV_OK) for c in d["cpv"] + sum((l["cpv"] for l in d["lotes"]), []))
    kw_ok = bool(KW.search(d["titulo"]))
    if not (cpv_ok or kw_ok):
        continue
    imp = num(d["sin_iva"]) or num(d["valor_estimado"])
    d["cpv_ok"], d["kw_ok"], d["importe_filtro"] = cpv_ok, kw_ok, imp
    if imp is not None and imp >= LIMITE:
        d["descarte"] = "importe"
    res.append(d)

res.sort(key=lambda d: (d.get("descarte", ""), -int(d["cpv_ok"]), d["importe_filtro"] or 0))
json.dump(res, open(os.path.join(os.path.dirname(__file__), "data", "candidatas.json"), "w", encoding="utf-8"),
          ensure_ascii=False, indent=1)
print("entradas totales:", len(entries), "| candidatas:", len(res),
      "| <límite:", sum(1 for d in res if "descarte" not in d))
for d in res:
    print(("X " if "descarte" in d else "- ") + f"{d['importe_filtro']} | cpv={d['cpv_ok']} kw={d['kw_ok']} | "
          f"{d['estado']} | {d['expediente']} | {d['organo'][:45]} | {d['titulo'][:90]} | {','.join(d['cpv'][:3])}")
