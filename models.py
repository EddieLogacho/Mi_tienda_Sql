from flask_login import UserMixin
from Conexion.conexion import obtener_conexion

class Usuario(UserMixin):

    def __init__(self, id, nombre, correo, password):
        self.id = id
        self.nombre = nombre
        self.correo = correo
        self.password = password

    @staticmethod
    def obtener_por_id(id):
        conn = obtener_conexion()
        cur = conn.cursor()
        cur.execute("SELECT id, nombre, correo, password FROM usuarios WHERE id=%s", (id,))
        row = cur.fetchone()
        conn.close()

        if row:
            return Usuario(row[0], row[1], row[2], row[3])
        return None

    @staticmethod
    def obtener_por_correo(correo):
        conn = obtener_conexion()
        cur = conn.cursor()
        cur.execute("SELECT id, nombre, correo, password FROM usuarios WHERE correo=%s", (correo,))
        row = cur.fetchone()
        conn.close()

        if row:
            return Usuario(row[0], row[1], row[2], row[3])
        return None