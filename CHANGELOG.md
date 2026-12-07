# Historial de versiones

## 1.3 — 18 de noviembre de 2026

Origen: preparación de la presentación del prototipo. La interfaz deja de mostrar rótulos de demostración y de datos ficticios; la documentación conserva el alcance del prototipo.

Cambiado

- Textos de pantalla sin "demostración", "ficticio", "ilustrativo" ni "académico". Se quitan el aviso superior y la sección de credenciales de la pantalla de ingreso; las credenciales quedan en `README.md` e `INICIO_UNIDAD3.md`.
- Códigos de prueba: instrumentos `INS-*` (antes `DEMO-*`), corredores `CORR-A` y `CORR-B` (antes `DEMO-A` y `DEMO-B`), usuarios "Operador A", "Operador B", "Supervisor general" y "Administrador del sistema".
- Orígenes y tipos de carga `montos`, `factores` y `bolsa` (antes `DJ1948-DEMO`, `factores-DEMO` y `bolsa-DEMO`); la consulta los muestra como "Carga de montos", "Carga de factores" y "Bolsa".
- La regla DEMO-1 aparece como regla de conversión CONV-1; DEMO-2 y DEMO-3, como "regla de catálogo" y "prioridad Bolsa". Siguen pendientes de validación de NUAM.
- Contraseña de prueba `Clave2026!` (antes `Demo2026!`).
- Esquema SQLite 3. Una base de una versión anterior se respalda en `data/respaldo_v1_<fecha>/` antes de crear la nueva.
- Presentación más sobria: fondo de la pantalla de ingreso, barra superior fija, filas alternadas en las tablas.

Agregado

- Caso W23, que revisa las pantallas de los cuatro perfiles y `app.js`. El total pasa de 90 a 91: 91 de 91 en Linux (`evidencias/ejecucion_completa_20261118_194433_000954`) y dentro de la imagen Docker 1.3 (`evidencias/ejecucion_completa_20261118_194527_662626`).
- Recorrido en Chrome con los cuatro usuarios (`evidencias/chrome_v13_20261118`) y prueba de humo del contenedor (`evidencias/docker_20261113/v1_3`).

Documentación posterior (18 al 20 de noviembre de 2026, sin cambios en el código)

- `docs/04-rubrica.md` incorpora el video de usabilidad del prototipo, presentado por Pablo Doussang y publicado en YouTube como no listado, con su enlace en la etapa Pruebas de DreamShaper.
- `docs/05-verificacion.md` agrega la prueba de la imagen Docker 1.3; `README.md` y `CONTRIBUTING.md` indican el nombre en pantalla de las reglas DEMO-1 a DEMO-3.
- `CONTRIBUTING.md` precisa que Pablo y María Jesús no tenían permisos de escritura en el repositorio y qué carpetas de `evidencias/` se suben.

Documentación de la Unidad 4 (6 de diciembre de 2026, sin cambios en el código)

- El prototipo se presenta con el nombre MCT. Se agregan el documento final (`docs/Documento_final_NUAM_Grupo4.docx`) y la presentación grabada por los tres integrantes (`docs/Presentacion_NUAM_Grupo4.pptx`).
- `docs/08-plan-de-mantencion.md` resume el plan de mantención del documento final, y `docs/09-rubrica-unidad4.md` relaciona la rúbrica de la Unidad 4 con la evidencia.
- `evidencias/plan_consulta_20261205` registra el plan de consulta de SQLite y los tiempos de la búsqueda con y sin índices.
- `evidencias/ensayo_demo_20261207` ensaya los once pasos de la demostración grabada (18 comprobaciones aprobadas), y el documento final agrega la sección 3.5 sobre viabilidad.
- `docs/05-verificacion.md` corrige el nombre del paquete entregado (`NUAM_Unidad_3_Implementacion_v1.3.zip`) y la versión con que lo compara el manifiesto (1.2.4).
- `MANIFIESTO_SHA256.json` no cambia: describe el paquete 1.3 entregado en DreamShaper. La revisión de dependencias con `pip-audit` del 6 de diciembre no encontró vulnerabilidades conocidas.

## 1.2.4 — 14 de noviembre de 2026

Origen: hallazgos H-05 a H-07 de la evaluación heurística (`docs/07-evaluacion-heuristica.md`).

Corregido

- H-05: a 700 px o menos, la consulta muestra cada calificación como tarjeta, con sus datos rotulados y las acciones visibles sin desplazamiento lateral.
- H-06: el formulario de creación abre vacío; los ejemplos quedan como texto de ayuda.
- H-07: validación propia en español que indica todos los campos pendientes de una vez, los marca y lleva el foco al primero.

Agregado

- Casos W21 y W22. El total pasa de 88 a 90; 90 de 90 dentro de la imagen Docker 1.2.4 (`evidencias/ejecucion_completa_20261114_153652_447706`).
- Capturas posteriores en `evidencias/heuristica_20261113/despues_v1_2_4` y nueva prueba de humo del contenedor en `evidencias/docker_20261113/v1_2_4`.

Sin cambios en la API ni en la escritura de calificaciones: la prueba de estrés de la versión 1.2 sigue vigente.

Cambiado

- La declaración de uso de IA (`docs/05-verificacion.md` y anexos D de los documentos) se refiere a un asistente de inteligencia artificial generativa, sin nombrar la herramienta, y cubre las versiones 1.1 a 1.2.4.
- El repositorio se volvió a publicar con el mismo nombre y el mismo historial. Las ejecuciones anteriores de GitHub Actions (2, 3 y 24) se citan por número; las capturas y los registros de esas versiones están en `evidencias/`.

## 1.2.3 — 14 de noviembre de 2026

Sin cambios en el código ni en las pruebas.

- Sesión de usabilidad simulada con tres perfiles ficticios, autorizada por el docente porque no hubo personas disponibles: 14 de 15 tareas sin ayuda (93,3 %). La única tarea con ayuda coincide con el hallazgo H-05 (`evidencias/usabilidad_simulada_20261114`, `docs/06-sesion-usabilidad.md`, sección 6.5).
- `CONTRIBUTING.md`, sección 1.1: aportes de Benjamín Concha, Pablo Doussang y María Jesús Erices en la Unidad 3, según lo informado por el equipo, y el acuerdo con el docente para que un integrante integre y publique el trabajo de todos.

## 1.2.2 — 13 de noviembre de 2026

Origen: evaluación heurística de la interfaz con las diez heurísticas de Nielsen (`docs/07-evaluacion-heuristica.md`).

Corregido

- H-01: el aviso de la última acción se oculta al cambiar de vista.
- H-02: la pantalla de ingreso decía "Unidad 2"; ahora indica la Unidad 3.
- H-03: la bitácora muestra el usuario y el código del corredor en lugar de sus identificadores, y la entidad "calificación" con tilde. La consulta de `/api/audit` agrega esos datos con una unión de lectura; la tabla de eventos y su cadena HMAC no cambian.
- H-04: los campos inactivos del formulario se distinguen con fondo gris y borde discontinuo.
- La descripción de DEMO-2 en el informe de `run_all_tests.py` correspondía a un diseño descartado ("un no inscrito nuevo se agrega"); ahora describe la regla entregada.

Agregado

- Casos W19 y W20 en `tests/test_v12.py`. El total pasa de 86 a 88; 88 de 88 dentro del contenedor (`evidencias/ejecucion_completa_20261113_185008_912162`).
- `evidencias/heuristica_20261113`: capturas antes y después de las correcciones, registro del recorrido y el script que lo generó.

Sin cambios en la escritura de calificaciones: la prueba de estrés de la versión 1.2 sigue vigente. H-05, H-06 y H-07 quedan como recomendaciones antes de un piloto.

## 1.2.1 — 13 de noviembre de 2026

Origen: revisión de la entrega frente a la rúbrica de la Unidad 3. No cambia el código de la aplicación, el esquema ni las pruebas.

Agregado

- Verificación del contenedor: la imagen del `Dockerfile` se construyó con Docker 29.9.3; 86 de 86 pruebas aprobaron dentro del contenedor y una prueba de humo comprobó CSRF, permisos del catálogo y persistencia del volumen tras reiniciar (`evidencias/docker_20261113`).
- `docs/06-sesion-usabilidad.md` y `docs/plantilla_sesion_usabilidad.csv`: guía para repetir con personas reales los elementos P-UX01, P-UX02 y P-UX05, que siguen en simulación hasta realizar la sesión.
- `CONTRIBUTING.md`, sección 5, y `.github/pull_request_template.md`: trabajo con cuentas propias, ramas y pull requests revisados por otro integrante.

Cambiado

- `Dockerfile`, `INICIO_UNIDAD3.md`, `README.md` y `docs/04-rubrica.md` dejan de indicar que la imagen no se construyó.
- `.gitignore` excluye las carpetas `data_sesion_*` de la sesión de usabilidad.

## 1.2 — 12 de noviembre de 2026

Origen: discrepancia D7. La prioridad entre Bolsa y corredor y el catálogo de instrumentos esperaban una definición de NUAM; el docente autorizó que el equipo las definiera para completar la demostración. Ambas reglas quedan pendientes de validación de NUAM.

Agregado

- Regla DEMO-2, catálogo de instrumentos. Tabla `instrumento` por mercado, con inscripción, estado y versión. Un inscrito debe figurar habilitado; un no inscrito fuera del catálogo se admite y, si figura, debe coincidir y estar habilitado. Se valida al crear, modificar, prevalidar y confirmar; en las escrituras, la condición va dentro de la misma sentencia `INSERT` o `UPDATE`. El supervisor agrega, deshabilita y habilita instrumentos (`/api/instruments`), y cada cambio queda en la bitácora. Nueva vista "Catálogo de instrumentos" y sugerencia de inscripción en el formulario.
- Regla DEMO-3, prioridad de la Bolsa. Tipo de carga y origen `bolsa-DEMO`, solo para el supervisor y en modo factor. Una fila de Bolsa reemplaza el registro del corredor con la misma llave, conserva su identificador y deja los valores anteriores en el evento `prioridad_bolsa`. El registro manual y las cargas del corredor no pueden reemplazarlo, y el operador no puede modificarlo ni desactivarlo. La consulta muestra la marca "Prioridad Bolsa".
- `ejemplos/06_bolsa_prioridad.csv` y `ejemplos/07_catalogo_rechazos.csv`.
- Suite `tests/test_v12.py` con 18 casos (W01 a W18). El total pasa de 68 a 86 casos.
- Respaldo automático: una base con esquema anterior se mueve, con sus archivos privados, a `data/respaldo_v1_<fecha>/` y se crea el esquema 2 (`PRAGMA user_version = 2`).
- `evidencias/chrome_v12_20261112`: recorrido de la interfaz con Chrome sin cabeza, capturas y el script que lo generó.

Cambiado

- Ocho definiciones de filas de prueba en `tests/test_demo.py` (casos I08, I10, I12, P02, S08, S15 y S16) y las filas de los lotes de `pruebas_estres.py` declaraban inscritos instrumentos inventados. Con DEMO-2 se rechazarían por el catálogo y algunas pruebas pasarían por un motivo distinto del que verifican, por lo que ahora se declaran no inscritas. Lo que cada prueba comprueba no cambió.
- La prueba de estrés descartó cuatro diseños previos de DEMO-2. Agregar al catálogo cada no inscrito nuevo, con un segundo evento de bitácora, llevó el P95 de guardado con 100 clientes a entre 7,2 y 7,7 s, con 26 a 29 respuestas 5xx. Las variantes con una consulta previa al catálogo o con disparadores de SQLite quedaron entre 3,0 y 3,5 s, con una respuesta 5xx cada una. La versión entregada evalúa la regla dentro de la sentencia de escritura y midió 1,549 s sin respuestas 5xx, frente a 1,491 s de la 1.1.1 en el mismo equipo (`evidencias/estres_v12_disenos_descartados_20261112`).
- Los pasos del flujo de GitHub Actions ya no indican la cantidad de suites, que cambia con cada versión.

## 1.1.1 — 11 de noviembre de 2026

Origen: primera ejecución de las pruebas en GitHub Actions con Windows.

Corregido

- En Windows, V06, V07 y V10 dejaban abierta la base SQLite temporal y `tearDown` no podía borrar su carpeta (WinError 32), con 65 de 68 casos aprobados (ejecución 2 de GitHub Actions). Las consultas directas de `tests/test_v11.py` usan ahora `contextlib.closing`. La aplicación no cambió.

Agregado

- `preparar.cmd`, `iniciar.cmd` y `verificar.cmd` para Windows, y `.gitattributes` para conservar sus finales de línea CRLF.
- `README.md` y guías numeradas en `docs/`: arquitectura y datos, seguridad, pruebas y resultados, rúbrica y verificación.
- `.github/workflows/verificacion.yml`: ejecuta las cuatro suites en Windows, mediante `verificar.cmd`, y en Ubuntu, con Python 3.12.

Verificación

- GitHub Actions: 68 de 68 en Windows y en Ubuntu (ejecución 3 de GitHub Actions). Con esto se cumple la repetición en Windows que la versión 1.1 dejó pendiente.
- Linux, Python 3.12.3: 68 de 68 (`evidencias/ejecucion_completa_20261112_014542_576470`).

## 1.1 — 11 de noviembre de 2026

Origen: discrepancias D3 y D5 del informe de pruebas de la Unidad 3 y revisión del paquete frente a la rúbrica.

Corregido

- D3: el atributo `pattern` del campo Instrumento ficticio escapa el guion (`[A-Za-z0-9._\-]`). Chrome 153 ya no informa la expresión como inválida y el aviso aparece en pantalla antes de enviar. El campo agrega un texto de ayuda en español.
- La página declara un ícono embebido (`data:`), por lo que el navegador deja de pedir `/favicon.ico` y desaparece el error 404 de la consola.

Agregado

- Registro operativo en `data/logs/operacion.log`: fecha, método, ruta declarada, estado HTTP, duración y perfil, sin cuerpos, búsquedas, cookies, tokens ni contraseñas. Rota a los 5 MB y conserva tres archivos anteriores.
- Variable `NUAM_ROLES_FACTOR_MANUAL` para limitar el ingreso manual de factores (formulario y cargas `factores-DEMO`). Sin la variable rige la matriz de la Unidad 2. Un intento denegado queda en la bitácora como `factor_manual_denegado`.
- `wsgi.py` y `requirements-servidor.txt` (Waitress 3.0.2), con `NUAM_DATA_DIR` para separar datos y código.
- `Dockerfile` y `.dockerignore`. No se construyó la imagen: el equipo de prueba no tenía el servicio de Docker.
- `pruebas_estres.py`: carga mixta sostenida con 20, 50 y 100 clientes, lotes sucesivos de 1.000 filas, memoria del proceso e integridad de datos y bitácora. Funciona en proceso o contra un servidor por HTTP.
- Suite `tests/test_v11.py` con diez casos (V01 a V10). El total pasa de 58 a 68 casos.
- `CONTRIBUTING.md`, `.gitignore` e instrucciones ampliadas en `INICIO_UNIDAD3.md` (Linux y macOS, usuarios, Waitress, Docker, estrés, registro y solución de problemas).

Optimizado

- SQLite trabaja en modo WAL. Con 100 clientes en proceso y 60 segundos por nivel, el P95 de guardado bajó de 7,41 s con 35 respuestas 503 a 1,99 s sin respuestas 5xx (`evidencias/estres_sin_wal_20261111_213848` frente a `evidencias/estres_20261111_214239`).

Verificación

- 68 de 68 casos aprobados con Python 3.12.3 en Linux (`evidencias/ejecucion_completa_*`).
- Estrés en proceso y por HTTP contra Waitress con ocho hilos: P95 de consultas y guardados bajo 3 s en los tres niveles, sin respuestas 5xx, filas persistidas iguales a las respuestas 201 y cadena HMAC válida.
- Chrome 153: sin mensajes en consola en v1.1; en v1.0 se reprodujeron el error del `pattern` y el 404 del ícono (`evidencias/chrome_d3_20261111`).

Pendiente

- Repetir la ejecución de v1.1 en Windows con Python 3.12, el entorno de la ejecución de v1.0.
- Prioridad entre datos de la Bolsa y del corredor, y catálogo de instrumentos habilitados (D7): requieren definición de NUAM.
- Los reportes en TinyDB se leen y reescriben completos; la previsualización de un lote de 1.000 filas pasó de 0,05 s a 0,19 s tras diez lotes.

## 1.0 — paquete de la Unidad 3

Cambios registrados en las evidencias de la Unidad 2 y antes de la entrega de la Unidad 3:

- 6 de octubre: la acción Inactivar pasa a llamarse Desactivar y la confirmación identifica el registro (UX01; UI01 a UI03).
- 6 de octubre: Cancelar en verde sólido y "Sí, desactivar" con borde rojo (UX02; UI07).
- 6 de octubre: los campos obligatorios rechazan nulos, booleanos y colecciones (MA01, MA02).
- 7 de octubre: el guardado por API evita el envío nativo del formulario; CSV y huellas largas se ajustan al ancho de pantalla.
- 7 de octubre: el resumen de carga se actualiza solo después de una confirmación exitosa (D1; UI08).
- 11 de noviembre: ejecución final, 58 de 58 casos aprobados en Windows con Python 3.12.
