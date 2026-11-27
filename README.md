# Asistente sintético de glosario para QA

Proyecto ficticio creado para validar la defensa práctica de LATAM Tech Challenge. No contiene datos de participantes, credenciales ni conexiones a servicios externos.

## Flujo
El usuario escribe un término. `responder` consulta una herramienta local que devuelve una definición; si falta el término o no existe, responde con un aviso. Un fallo inesperado de la herramienta produce un mensaje genérico y no expone el error interno.

## Ejecutar y probar
Con Python 3, ejecutar `python asistente.py` o `python -m unittest -v` en esta carpeta. La prueba `test_error_herramienta` inyecta un fallo controlado.

## Límites
Es un prototipo determinista sin modelo generativo ni conexión a servicios. No demuestra calidad de IA ni debe utilizarse con datos sensibles. Su autoría para este ensayo es automatizada y el código es evidencia sintética de QA.
