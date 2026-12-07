# Ensayo del recorrido de la demostración

Ejecución del 7 de diciembre de 2026, con el código de la versión 1.3 sin cambios, Python 3.13.18 y la base de demostración creada en una carpeta temporal. No forma parte de las 91 pruebas automatizadas: comprueba que los once pasos de la demostración grabada de la Unidad 4 (lámina 7 de `docs/Presentacion_NUAM_Grupo4.pptx`) funcionan en el orden en que se muestran.

```powershell
.\.venv\Scripts\python.exe evidencias\ensayo_demo_20261207\ensayo_demo.py
```

El script usa las mismas rutas que la interfaz: consulta como `operador_a`, calcula 250 sobre 1000 en Conversión de montos, crea INS-BETA con monto 300 y base 1000, la modifica a 350, la desactiva, genera los mismos archivos que los botones «Probar ejemplo con errores» y «Probar ejemplo válido» de la pantalla de cargas, confirma el lote válido, consulta como `operador_b`, revisa el catálogo y carga `ejemplos/06_bolsa_prioridad.csv` como `supervisor`, verifica la bitácora y entra como `admin`.

`resultado.txt` registra las 18 comprobaciones aprobadas: factor 0,250000 con la regla CONV-1 en Conversión de montos; factor 0,300000 al crear y 0,350000 al modificar, con la versión del registro de 1 a 2; baja lógica; ejemplo con errores rechazado (2 de 3 filas: una repetida y otra con un período inexistente) y ejemplo válido confirmado (1 fila); `operador_b` sin acceso a INS-ALFA; archivo de la Bolsa que reemplaza el registro manual (origen `bolsa`, factor 0,300000); bitácora íntegra con 13 eventos visibles para el supervisor; y administrador que ve usuarios, pero recibe 403 al consultar calificaciones.
