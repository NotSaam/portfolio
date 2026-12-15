"""Resumen de asistencia por alumno y grupo.

Lee alumnos.csv y asistencias.csv, limpia los datos, avisa de lo que no
cuadra y escribe resumen.csv. Uso: python resumen.py
"""
import csv
from collections import defaultdict
from datetime import date
from pathlib import Path

UMBRAL = 0.70  # por debajo, el alumno sale en alertas
CARPETA = Path(__file__).parent


def leer_alumnos(ruta):
    alumnos = {}
    for fila in csv.DictReader(open(ruta, encoding="utf-8")):
        alumnos[int(fila["id"])] = {
            "nombre": fila["nombre"].strip(),
            "grupo": fila["grupo"].strip(),
            "email": fila["email"].strip(),
        }
    return alumnos


def leer_asistencias(ruta, alumnos, incidencias):
    """Devuelve {alumno_id: {fecha: asistio}}, descartando filas inválidas."""
    registros = defaultdict(dict)
    for n, fila in enumerate(csv.DictReader(open(ruta, encoding="utf-8")), start=2):
        alumno_id = int(fila["alumno_id"])
        if alumno_id not in alumnos:
            incidencias.append(f"Línea {n}: alumno {alumno_id} no existe en alumnos.csv")
            continue
        try:
            fecha = date.fromisoformat(fila["fecha"].strip())
        except ValueError:
            incidencias.append(f"Línea {n}: fecha vacía o inválida ({fila['fecha']!r})")
            continue
        valor = fila["asistio"].strip()
        if valor not in ("0", "1"):
            incidencias.append(f"Línea {n}: valor de asistencia inválido ({valor!r})")
            continue
        if fecha in registros[alumno_id]:
            incidencias.append(f"Línea {n}: registro duplicado de {alumno_id} el {fecha}")
            continue
        registros[alumno_id][fecha] = valor == "1"
    return registros


def main():
    incidencias = []
    alumnos = leer_alumnos(CARPETA / "alumnos.csv")
    registros = leer_asistencias(CARPETA / "asistencias.csv", alumnos, incidencias)

    filas = []
    for alumno_id, alumno in sorted(alumnos.items()):
        clases = registros.get(alumno_id, {})
        if not alumno["email"]:
            incidencias.append(f"{alumno['nombre']} no tiene email: no podrá recibir el informe")
        if not clases:
            incidencias.append(f"{alumno['nombre']} no tiene ningún registro de asistencia")
            continue
        asistidas = sum(clases.values())
        filas.append({
            "grupo": alumno["grupo"],
            "alumno": alumno["nombre"],
            "clases": len(clases),
            "asistidas": asistidas,
            "porcentaje": round(100 * asistidas / len(clases), 1),
        })

    filas.sort(key=lambda f: (f["grupo"], f["porcentaje"]))
    with open(CARPETA / "resumen.csv", "w", newline="", encoding="utf-8") as f:
        escritor = csv.DictWriter(f, fieldnames=filas[0].keys())
        escritor.writeheader()
        escritor.writerows(filas)

    print("RESUMEN POR GRUPO")
    por_grupo = defaultdict(list)
    for fila in filas:
        por_grupo[fila["grupo"]].append(fila)
    for grupo, lista in por_grupo.items():
        media = sum(f["porcentaje"] for f in lista) / len(lista)
        print(f"\n{grupo}  (media {media:.1f} %)")
        for f in lista:
            alerta = "  <-- por debajo del 70 %" if f["porcentaje"] < UMBRAL * 100 else ""
            print(f"  {f['alumno']:<14} {f['asistidas']}/{f['clases']}  {f['porcentaje']:>5} %{alerta}")

    print("\nINCIDENCIAS EN LOS DATOS")
    for incidencia in incidencias:
        print(f"  - {incidencia}")


if __name__ == "__main__":
    main()
