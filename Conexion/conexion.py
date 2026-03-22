import mysql.connector

DB_CONFIG = {
    "host": "localhost",
    "user": "root",
    "password": "",
    "database": "inventario",
    "port": 3304
}

def obtener_conexion():
    return mysql.connector.connect(**DB_CONFIG)