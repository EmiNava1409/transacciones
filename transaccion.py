import mysql.connector
import time

conexion = mysql.connector.connect(
    host="localhost",
    user="root",
    password="1234",
    database="login_mvc",
    autocommit= True
)

cursor = conexion.cursor()

try:
    # Obtener ID de conexión MySQL
    cursor.execute("SELECT CONNECTION_ID()")
    proceso_id = cursor.fetchone()[0]

    cursor.execute("START TRANSACTION")
    print(f"Transacción iniciada. ID de proceso: {proceso_id}")

    # Paso 1: Descontar dinero de la cuenta origen
    cursor.execute("UPDATE cuentas SET saldo = saldo - 100 WHERE id = 2")
    print("Paso 1: Saldo descontado.")

    print("Esperando 15 segundos para pruebas...")
    time.sleep(20)

    transferencia_realizada = False

    # Paso 2: Acreditar dinero en la cuenta destino
    cursor.execute("UPDATE cuentas SET saldo = saldo + 100 WHERE id = 1")
    transferencia_realizada = True

    # Si la transferencia no se realizó, cancelar todo
    if not transferencia_realizada:
        raise Exception("No se pudo completar la transferencia.")

    print("Paso 2: Saldo acreditado.")

    conexion.commit()
    print("Transacción completada correctamente (COMMIT).")

except Exception as e:
    conexion.rollback()
    print("No se pudo realizar la transacción.")
    print("Todos los cambios fueron revertidos (ROLLBACK).")
    print(f"Error: {e}")

finally:
    cursor.close()
    conexion.close()
    print("Conexión cerrada.")