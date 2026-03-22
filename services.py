from Conexion.conexion import obtener_conexion

class ProductosRepo:

    def listar_productos(self):
        conn = obtener_conexion()
        cur = conn.cursor()
        cur.execute("SELECT id, nombre, descripcion, precio, stock FROM productos ORDER BY id DESC")
        rows = cur.fetchall()
        conn.close()

        return [
            {"id": r[0], "nombre": r[1], "descripcion": r[2], "precio": r[3], "stock": r[4]}
            for r in rows
        ]

    def listar_destacados(self, limite=4):
        conn = obtener_conexion()
        cur = conn.cursor()
        cur.execute("SELECT id, nombre, descripcion, precio, stock FROM productos ORDER BY id DESC LIMIT %s", (limite,))
        rows = cur.fetchall()
        conn.close()

        return [
            {"id": r[0], "nombre": r[1], "descripcion": r[2], "precio": r[3], "stock": r[4]}
            for r in rows
        ]

    def obtener(self, id):
        conn = obtener_conexion()
        cur = conn.cursor()
        cur.execute("SELECT id, nombre, descripcion, precio, stock FROM productos WHERE id=%s", (id,))
        row = cur.fetchone()
        conn.close()

        if row:
            return {"id": row[0], "nombre": row[1], "descripcion": row[2], "precio": row[3], "stock": row[4]}
        return None

    def crear(self, nombre, descripcion, precio, stock):
        conn = obtener_conexion()
        cur = conn.cursor()
        cur.execute(
            "INSERT INTO productos (nombre, descripcion, precio, stock) VALUES (%s, %s, %s, %s)",
            (nombre, descripcion, precio, stock)
        )
        conn.commit()
        conn.close()

    def actualizar(self, id, nombre, descripcion, precio, stock):
        conn = obtener_conexion()
        cur = conn.cursor()
        cur.execute(
            "UPDATE productos SET nombre=%s, descripcion=%s, precio=%s, stock=%s WHERE id=%s",
            (nombre, descripcion, precio, stock, id)
        )
        conn.commit()
        conn.close()

    def eliminar(self, id):
        conn = obtener_conexion()
        cur = conn.cursor()
        cur.execute("DELETE FROM productos WHERE id=%s", (id,))
        conn.commit()
        conn.close()