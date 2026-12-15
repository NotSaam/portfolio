# Práctica: resumen de asistencia (Essential for Business)

Ejercicio de prueba parecido al de la entrevista. Ejecútalo con:

```bash
python resumen.py
```

## El enunciado que simula

> Tienes un listado de alumnos y otro de asistencias. Saca un resumen de asistencia por alumno y por grupo, marca quién está por debajo del 70 % y avisa de cualquier cosa rara en los datos.

## Las trampas que tienen los datos (a propósito)

| Línea | Problema | Qué hace el script |
|---|---|---|
| 12 | Ana tiene dos registros el mismo día | Cuenta solo uno (si no, inflaría su %) |
| 13 | Asistencia escrita como `si` en vez de 1/0 | La descarta y avisa |
| 19 | Registro de Sara sin fecha | Lo descarta y avisa |
| 25 | Asistencia de un alumno 9 que no existe | La descarta y avisa |
| alumnos.csv | Sara no tiene email | Avisa: no le llegará el informe |
| alumnos.csv | David no tiene ninguna asistencia | No sale en el resumen (0 de 0 no es 0 %) y avisa |
| alumnos.csv | `" David Ruiz "` con espacios | Se limpian con `strip()` |

## Cómo explicarlo en la conversación (en 1 minuto)

1. **Primero miré los datos** antes de programar, y vi que no estaban limpios.
2. **Decidí descartar, no adivinar**: si un dato es dudoso (un `si`, una fecha vacía), no lo invento; lo saco del cálculo y lo dejo en una lista de incidencias para que alguien de operaciones lo revise.
3. **Los duplicados cuentan una vez**: si no, un alumno con registros repetidos parecería que va más de lo que va.
4. **Alumno sin registros ≠ 0 % de asistencia**: puede que aún no haya empezado. Lo aviso aparte en vez de mandar un "0 %" alarmista a un cliente.
5. **Salida doble**: un CSV para abrir en Excel y un resumen legible para la persona de operaciones.

## La misma idea en SQL

```sql
SELECT a.grupo_id, a.id, a.nombre,
       COUNT(DISTINCT s.fecha)                       AS clases,
       ROUND(100.0 * AVG(s.asistio), 1)              AS porcentaje
FROM alumnos a
JOIN asistencias s ON s.alumno_id = a.id
WHERE s.fecha IS NOT NULL AND s.asistio IN (0, 1)
GROUP BY a.grupo_id, a.id, a.nombre
HAVING AVG(s.asistio) < 0.7
ORDER BY a.grupo_id, porcentaje;
```

Ojo: en SQL los duplicados siguen contando en el `AVG`. Para quitarlos, primero se agrupa por alumno y fecha en una subconsulta.

## Para practicar tú

- Cambia el umbral a 80 % y mira quién entra.
- Añade un resumen por semana.
- Haz que genere un texto corto por cliente ("Este mes Laura ha asistido a 3 de 4 clases").
