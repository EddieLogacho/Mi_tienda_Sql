# Conexion/conexion.py
import os
import mysql.connector
from dotenv import load_dotenv

load_dotenv()

DB_CONFIG = {
    "host": os.getenv("DB_HOST", "127.0.0.1"),
    "port": int(os.getenv("DB_PORT", "3306")),
    "user": os.getenv("DB_USER", "root"),
    "password": os.getenv("DB_PASSWORD", ""),
    "database": os.getenv("DB_NAME", "inventario"),
    "use_pure": True,             # Fuerza el driver puro -> errores más claros
    "connection_timeout": 10,     # Evita colgarse
    # "auth_plugin": "mysql_native_password",  # Descomenta si el error menciona plugin
}

def obtener_conexion():
    return mysql.connector.connect(**DB_CONFIG)