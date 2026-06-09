# Sistema de Transacciones con Logs

Proyecto simple para demostrar:

- COMMIT
- ROLLBACK
- Logs
- time.sleep()
- simulación de fallo
- recuperación de transacciones



## PASO 1

Ejecutar database.sql en MySQL Workbench.



## PASO 2

Instalar librería:

pip install mysql-connector-python


## PASO 3

Ejecutar:

python transaccion.py


## OPCIÓN 1

Hace COMMIT correctamente.


## OPCIÓN 2

Simula error:
- descuenta dinero
- espera 10 segundos
- genera fallo
- hace rollback


## LOGS

Se genera automáticamente:

logs.txt

Ahí queda registrado:
- inicio de transacción
- descuentos
- errores
- commit
- rollback

