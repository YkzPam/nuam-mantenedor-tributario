"""Plan de consulta y tiempo de la búsqueda de calificaciones con y sin índices.
Base temporal con el schema.sql real y 100.000 filas de prueba repartidas en 10 corredores."""
import json, random, sqlite3, statistics, sys, time

SCHEMA = sys.argv[1]
random.seed(7)
c = sqlite3.connect(':memory:')
c.executescript(open(SCHEMA, encoding='utf-8').read())
c.executemany('INSERT INTO corredor(id,codigo,nombre) VALUES(?,?,?)', [(i, f'CORR-{i}', f'C{i}') for i in range(1, 11)])
c.executemany(
    'INSERT INTO calificacion(corredor_id,mercado,periodo,instrumento,calificacion,inscrito,factor,origen,activo,creado,actualizado) '
    'VALUES(?,?,?,?,?,0,"0.250000","manual",1,"t","t")',
    [(random.randint(1, 10), random.choice(['SCL', 'COL', 'LIM']), f'2026-{random.randint(1, 12):02d}', f'INS-{i}', 'Tributaria general') for i in range(100000)])
c.commit(); c.execute('ANALYZE')
P = (3, '2026-10', 'SCL')
W = 'c.activo=1 AND c.corredor_id IN (?) AND c.periodo=? AND c.mercado=?'
Q = {'pagina': 'SELECT c.*,b.codigo corredor FROM calificacion c JOIN corredor b ON b.id=c.corredor_id WHERE ' + W + ' ORDER BY c.id DESC LIMIT 50',
     'conteo': 'SELECT count(*) FROM calificacion c WHERE ' + W}

def medir(etiqueta):
    out = {}
    for k, q in Q.items():
        ts = []
        for _ in range(300):
            a = time.perf_counter(); c.execute(q, P).fetchall(); ts.append(time.perf_counter() - a)
        out[k] = {'plan': [r[3] for r in c.execute('EXPLAIN QUERY PLAN ' + q, P)], 'mediana_ms': round(statistics.median(ts) * 1000, 3)}
    return {etiqueta: out}

res = {'sqlite': sqlite3.sqlite_version, 'filas': 100000,
       'coincidencias': c.execute('SELECT count(*) FROM calificacion c WHERE ' + W, P).fetchone()[0]}
res.update(medir('con_indices'))
LLAVE = 'SELECT id,origen,version FROM calificacion WHERE corredor_id=? AND mercado=? AND periodo=? AND instrumento=? AND calificacion=? AND activo=1'
res['plan_llave'] = [r[3] for r in c.execute('EXPLAIN QUERY PLAN ' + LLAVE, (3, 'SCL', '2026-10', 'INS-5', 'Tributaria general'))]
c.execute('DROP INDEX ix_calificacion_busqueda'); c.execute('DROP INDEX uq_calificacion_provisional'); c.execute('ANALYZE')
res.update(medir('sin_indices'))
print(json.dumps(res, ensure_ascii=False, indent=1))
