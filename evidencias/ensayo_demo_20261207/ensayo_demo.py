"""Ensayo automático del recorrido de la demostración de la Unidad 4 (lámina 7), sobre una base temporal."""
import io, sys, tempfile, json
from pathlib import Path
R = Path(__file__).resolve().parents[2]; sys.path.insert(0, str(R)); sys.path.insert(0, str(R / 'vendor'))
import app as demo
tmp = Path(tempfile.mkdtemp(prefix='ensayo-'))
appl = demo.create_app(tmp / 'seed', testing=True)
def client(login):
    c = appl.test_client(); tok = c.get('/api/me').json['csrf']
    r = c.post('/api/login', json=dict(login=login, password=demo.DEMO_PASSWORD), headers={'X-CSRF-Token': tok}); assert r.status_code == 200, (login, r.status_code)
    return c
def h(c): return {'X-CSRF-Token': c.get('/api/me').json['csrf']}
def ok(n, cond, info=''): print(('OK   ' if cond else 'FALLA'), n, info); assert cond
op = client('operador_a')
r = op.get('/api/ratings?q=INS-ALFA').json; ok('1 consulta operador_a', r['total'] == 1, [i['corredor'] for i in r['items']])
brokers = {i['corredor']: i['corredor_id'] for i in r['items']}
b = op.post('/api/ratings', json=dict(broker=brokers['CORR-A'], market='SCL', period='2026-10', instrument='INS-BETA', rating='Tributaria general', registered='1', mode='monto', amount='300', base='1000'), headers=h(op))
ok('2 crear INS-BETA', b.status_code == 201, b.json); rid = b.json['id']
d = op.get(f'/api/ratings/{rid}').json['item']; ok('2 factor', d['factor'] == '0.300000', d['factor'])
u = op.put(f'/api/ratings/{rid}', json=dict(broker=brokers['CORR-A'], market='SCL', period='2026-10', instrument='INS-BETA', rating='Tributaria general', registered='1', mode='monto', amount='350', base='1000', version=d['version']), headers=h(op))
d2 = op.get(f'/api/ratings/{rid}').json['item']; ok('3 modificar', u.status_code == 200 and d2['factor'] == '0.350000' and d2['version'] == d['version'] + 1, (u.status_code, d2['factor'], d2['version']))
x = op.delete(f'/api/ratings/{rid}', json=dict(version=d2['version']), headers=h(op)); ok('4 desactivar', x.status_code == 200, x.status_code)
ok('4 ya no aparece', op.get('/api/ratings?q=INS-BETA').json['total'] == 0)
def prev(c, f, kind='montos'):
    return c.post('/api/batches/preview', data={'broker': str(brokers['CORR-A']), 'kind': kind, 'file': (io.BytesIO((R / 'ejemplos' / f).read_bytes()), f)}, headers=h(c))
p = prev(op, '03_campos_incompletos.csv'); ok('5 carga con errores rechazada', p.json['can_confirm'] is False and p.json['invalid'] >= 1, {k: p.json.get(k) for k in ('total', 'valid', 'invalid')})
p = prev(op, '01_montos_valido.csv'); ok('6 previsualizar válida', p.json['can_confirm'] is True, {k: p.json.get(k) for k in ('total', 'valid', 'invalid')})
c = op.post(f"/api/batches/{p.json['id']}/confirm", json={}, headers=h(op)); ok('6 confirmar', c.status_code == 200, c.json)
ob = client('operador_b'); ok('7 operador_b no ve INS-ALFA', ob.get('/api/ratings?q=INS-ALFA').json['total'] == 0)
sp = client('supervisor'); ins = sp.get('/api/instruments'); ok('8 catálogo', ins.status_code == 200, len(ins.json.get('items', [])))
p = prev(sp, '06_bolsa_prioridad.csv', 'bolsa'); ok('9 previsualizar Bolsa', p.json['can_confirm'] is True, {k: p.json.get(k) for k in ('total', 'valid', 'invalid', 'replacements')})
c = sp.post(f"/api/batches/{p.json['id']}/confirm", json={}, headers=h(sp)); ok('9 confirmar Bolsa', c.status_code == 200, c.json)
a = [i for i in sp.get('/api/ratings?q=INS-ALFA').json['items']]; ok('9 INS-ALFA ahora Bolsa', a and a[0]['origen'] == 'bolsa' and a[0]['factor'] == '0.300000', [(i['origen'], i['factor']) for i in a])
au = sp.get('/api/audit').json; ok('10 bitácora íntegra', au['integrity'] is True, (len(au['items']), sorted({i['accion'] for i in au['items']})))
ad = client('admin'); ok('11 admin ve usuarios', ad.get('/api/users').status_code == 200); ok('11 admin sin calificaciones', ad.get('/api/ratings').status_code == 403, ad.get('/api/ratings').status_code)
print('ENSAYO COMPLETO SIN ERRORES')
