# Plan de consulta de la búsqueda de calificaciones

Medición del 5 de diciembre de 2026, hecha para la Unidad 4 con el código de la versión 1.3 sin cambios. No forma parte de las 91 pruebas automatizadas.

`plan_consulta.py` crea una base SQLite en memoria con `schema.sql`, carga 100.000 calificaciones de prueba (semilla fija, 10 corredores, tres mercados y doce períodos) y ejecuta las dos consultas que arma `/api/ratings` al filtrar por corredor, período y mercado: la página de 50 resultados y el conteo. Para cada una guarda el resultado de `EXPLAIN QUERY PLAN` y la mediana de 300 ejecuciones. Después elimina los índices `ix_calificacion_busqueda` y `uq_calificacion_provisional` y repite la medición. También registra el plan de la búsqueda de la llave de negocio que precede a cada guardado.

```powershell
.\.venv\Scripts\python.exe evidencias\plan_consulta_20261205\plan_consulta.py schema.sql
```

`resultado.json` es la salida de la ejecución con Python 3.13.18 y SQLite 3.53.1:

| Consulta | Plan con índices | Mediana | Plan sin índices | Mediana |
|---|---|---|---|---|
| Página de 50 resultados | `SEARCH c USING INDEX ix_calificacion_busqueda` | 0,074 ms | `SCAN c` | 1,041 ms |
| Conteo de resultados | `SEARCH c USING COVERING INDEX ix_calificacion_busqueda` | 0,010 ms | `SCAN c` | 4,909 ms |

Con Python 3.12.3 y SQLite 3.45.1 el script entregó los mismos planes y las mismas 265 coincidencias. Los tiempos cambian entre ejecuciones y equipos; lo que se mantiene es la diferencia entre buscar por índice y recorrer la tabla completa.

Límites: datos de prueba, base en memoria y un solo equipo. No reemplaza una medición con el volumen y la infraestructura de NUAM.
