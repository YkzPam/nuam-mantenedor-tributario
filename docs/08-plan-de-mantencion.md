# 8. Plan de mantención

Resumen de la sección 10 del documento final de la Unidad 4 (`docs/Documento_final_NUAM_Grupo4.docx`), donde están el desarrollo completo y las referencias. El plan describe cómo se mantendría MCT si NUAM lo pone en marcha, desde un piloto con dos corredores hasta su reemplazo. Las horas, los plazos y las metas son propuestas del equipo: el prototipo no ha operado con datos reales y no existe una línea base.

## 8.1 Alcance

Cubre el código de la aplicación, las bases SQLite y TinyDB (o sus equivalentes administrados), las dependencias de Python, el servidor Waitress, la imagen Docker, las reglas de negocio versionadas y la documentación. Los tipos de mantención siguen la norma ISO/IEC/IEEE 14764:2022. Esa norma no incluye la operación, por lo que los respaldos y la administración del servidor se agregan como actividades operativas.

## 8.2 Tipos de mantención

| Tipo | Qué cubre | Ejemplos en MCT |
|---|---|---|
| Correctiva | Fallas en uso | Un redondeo distinto al esperado, un error al confirmar un lote, una verificación de la bitácora que falla |
| Adaptativa | Cambios del entorno | Nueva versión de Python o Flask, migración a PostgreSQL administrado, Ley 21.719, instrucciones de la CMF, nuevos formatos de la Bolsa |
| Perfectiva | Mejoras | Reemplazar la regla CONV-1 por la que apruebe NUAM, reportes exportables, menor tiempo de guardado |
| Preventiva | Defectos latentes | Dependencias vulnerables, capa de repositorio para las consultas SQL, más pruebas, revisión de respaldos |

## 8.3 Roles

| Rol | Responsabilidad | Horas al mes |
|---|---|---|
| Responsable del producto (NUAM) | Aprueba reglas de cálculo, llave de negocio, formatos y prioridades | 4 |
| Líder técnico | Clasifica solicitudes, revisa cada cambio, decide despliegues y actualiza el plan | 16 |
| Desarrollador | Corrige errores, actualiza dependencias, programa mejoras y amplía las pruebas | 40 |
| Administrador de plataforma | Respaldos, restauración, parches, certificados, monitoreo y capacidad | 12 |
| Encargado de seguridad (NUAM) | Vulnerabilidades, permisos, bitácora y reporte de incidentes | 6 |
| Usuarios clave (operador y supervisor) | Reportan fallas y validan correcciones | 2 cada uno |

El trabajo técnico suma 78 horas al mes, sin contar a los usuarios clave. Cada cambio lo revisa una persona distinta de quien lo programó.

Los recursos técnicos son el repositorio en GitHub con GitHub Actions, un ambiente de pruebas separado del productivo, la imagen Docker versionada, un servicio de respaldo fuera del servidor, el registro operativo con la verificación de la bitácora y un registro de solicitudes de mantención. El ambiente de pruebas y el servicio de respaldo los debe disponer NUAM.

## 8.4 Frecuencias

| Frecuencia | Actividad |
|---|---|
| Diaria | Respaldos, errores 5xx del registro operativo e integridad de la bitácora |
| Semanal | Alertas de vulnerabilidades con OSV o `pip-audit` y clasificación de solicitudes |
| Mensual | Parches en una ventana acordada, las 91 pruebas, la prueba de humo del contenedor y una restauración de respaldo |
| Trimestral | Prueba de estrés con 100 clientes, revisión de perfiles y corredores, y revisión con NUAM de las reglas pendientes |
| Semestral | Evaluación heurística, prueba con usuarios y revisión frente al OWASP Top 10 vigente |
| Anual | Versión de Python y bibliotecas principales; revisión del plan y de la arquitectura de datos |

La optimización también tiene calendario: cada trimestre, junto con la prueba de estrés, se repite la medición del plan de consulta ([evidencias/plan_consulta_20261205](../evidencias/plan_consulta_20261205/NOTA.md)) y se compara el percentil 95 del guardado con la medición anterior. Se propone que una consulta que recorra la tabla completa, o un guardado que empeore más de un 20 %, entre como mantención perfectiva de prioridad alta.

Python 3.12 solo recibe correcciones de seguridad y su soporte termina en octubre de 2028, así que la migración a 3.13 o 3.14 debería hacerse durante 2027, con la suite completa como criterio de aceptación.

## 8.5 Plazos según severidad

| Severidad | Ejemplo | Primera respuesta | Solución o mitigación |
|---|---|---|---|
| Crítica | Sistema caído, acceso a datos de otro corredor o bitácora que no verifica | 1 hora | 4 horas |
| Alta | Una función principal no opera y no hay alternativa | 4 horas | 1 día hábil |
| Media | Una función falla, pero hay una alternativa manual | 1 día hábil | 5 días hábiles |
| Baja | Error de texto o mejora menor | 3 días hábiles | Próxima ventana mensual |

## 8.6 Procedimiento de cambio

El flujo es el de `CONTRIBUTING.md`: la solicitud se registra y se clasifica, el cambio se hace en una rama propia, GitHub Actions ejecuta las 91 pruebas en Windows y Ubuntu, otra persona revisa el código y el cambio se despliega con la imagen Docker en la ventana acordada. Cada versión de código queda en `CHANGELOG.md` con su manifiesto SHA-256. Si un cambio no supera las pruebas o la revisión, no se despliega, y la imagen anterior queda disponible para volver atrás.

## 8.7 Escalabilidad

La migración a PostgreSQL y a una base documental administrada se activa con cualquiera de estas condiciones: el percentil 95 del guardado supera 1,5 s durante una semana, más de 20 usuarios necesitan escribir al mismo tiempo o NUAM exige alta disponibilidad. El primer paso es trasladar las consultas SQL de `app.py` a una capa de repositorio, para que el cambio de motor quede acotado y las 91 pruebas comprueben que el comportamiento no cambió.

## 8.8 Indicadores

| Indicador | Meta propuesta |
|---|---|
| Disponibilidad mensual en horario hábil | 99,5 % o más |
| Tiempo medio de resolución de incidencias críticas | 4 horas o menos |
| Incidencias resueltas dentro del plazo de su severidad | 95 % o más |
| Vulnerabilidades críticas o altas abiertas por más de 7 días | Ninguna |
| Pruebas aprobadas antes de cada despliegue | 100 % |
| Restauración de respaldo probada | Una al mes |
| Percentil 95 del guardado con la carga habitual | 1,5 s o menos |

La primera revisión semanal de dependencias se hizo el 6 de diciembre de 2026: `pip-audit` sobre `requirements-lock.txt` no encontró vulnerabilidades conocidas en las nueve dependencias fijadas.
