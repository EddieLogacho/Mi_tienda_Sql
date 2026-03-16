from Conexion.conexion import obtener_conexion
import mysql.connector
import traceback

try:
    con = obtener_conexion()
    cur = con.cursor(dictionary=True)
    cur.execute("SELECT DATABASE() AS db, VERSION() AS version;")
    print("INFO:", cur.fetchone())
    cur.execute("SHOW TABLES;")
    print("Tablas:")
    for fila in cur.fetchall():
        print(" -", fila)
    con.close()
    print("✅ Conexión y consulta OK.")
except mysql.connector.Error as e:
    print("❌ mysql.connector.Error")
    print("  errno   :", e.errno)
    print("  sqlstate:", e.sqlstate)
    print("  msg     :", e.msg)
    traceback.print_exc()
except Exception as e:
    print("❌ Exception:", repr(e))
    traceback.print_exc()