from flask import Flask, render_template, request, redirect, url_for
# Importamos la función de conexión que creaste en la carpeta Conexion
from Conexion.conexion import obtener_conexion

app = Flask(__name__)

# --- RUTA: INICIO (Punto 4: Consultar) ---
@app.route("/")
def index():
    conexion = obtener_conexion()
    with conexion.cursor() as cursor:
        # Traemos solo 4 productos para la sección de destacados
        cursor.execute("SELECT * FROM productos LIMIT 4")
        destacados = cursor.fetchall()
    conexion.close()
    return render_template("index.html", productos_destacados=destacados, active_page="home")

# --- RUTA: CATÁLOGO (Búsqueda) ---
@app.route("/catalogo")
def catalogo():
    q = request.args.get("q", "").strip()
    conexion = obtener_conexion()
    with conexion.cursor() as cursor:
        if q:
            # Buscamos en la base de datos por nombre
            query = "SELECT * FROM productos WHERE nombre LIKE %s"
            cursor.execute(query, ('%' + q + '%',))
        else:
            cursor.execute("SELECT * FROM productos")
        productos = cursor.fetchall()
    conexion.close()
    return render_template("catalogo.html", productos=productos, query=q, active_page="catalogo")

# --- RUTA: USUARIOS (Punto 4: Listar y Mostrar en HTML) ---
@app.route("/usuarios")
def lista_usuarios():
    conexion = obtener_conexion()
    with conexion.cursor() as cursor:
        cursor.execute("SELECT id_usuario, nombre, mail, rol FROM usuarios")
        usuarios = cursor.fetchall()
    conexion.close()
    return render_template("usuarios.html", usuarios=usuarios)

# --- RUTA: INSERTAR USUARIO (Punto 4: Insertar) ---
@app.route("/registrar_usuario", methods=['POST'])
def registrar_usuario():
    nombre = request.form['nombre']
    mail = request.form['mail']
    password = request.form['password'] # Aquí recibes la clave del formulario
    
    conexion = obtener_conexion()
    with conexion.cursor() as cursor:
        sql = "INSERT INTO usuarios (nombre, mail, password_hash) VALUES (%s, %s, %s)"
        cursor.execute(sql, (nombre, mail, password))
    conexion.commit()
    conexion.close()
    return redirect(url_for('lista_usuarios'))

# --- RUTA: ELIMINAR (Punto 4: Eliminar) ---
@app.route("/eliminar_usuario/<int:id>")
def eliminar_usuario(id):
    conexion = obtener_conexion()
    with conexion.cursor() as cursor:
        cursor.execute("DELETE FROM usuarios WHERE id_usuario = %s", (id,))
    conexion.commit()
    conexion.close()
    return redirect(url_for('lista_usuarios'))

@app.route("/about")
def about():
    return render_template("about.html", active_page="about")

if __name__ == "__main__":
    app.run(debug=True)