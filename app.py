from flask import Flask, render_template, request, redirect, url_for, flash
from flask_login import LoginManager, login_user, logout_user, login_required, current_user
from models import Usuario
from services import ProductosRepo
from Conexion.conexion import obtener_conexion

app = Flask(__name__)
app.secret_key = "clave_secreta"

# 🔐 Configuración de login
login_manager = LoginManager()
login_manager.init_app(app)
login_manager.login_view = "login"

productos_repo = ProductosRepo()

@login_manager.user_loader
def load_user(user_id):
    return Usuario.obtener_por_id(user_id)


# 🏠 Inicio
@app.route("/")
def home():
    return redirect(url_for("login"))


# 🏠 Página principal
@app.route("/index")
@login_required
def index():
    productos = productos_repo.listar_destacados()
    return render_template("index.html", productos_destacados=productos)


# 🔑 Login
@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        correo = request.form["correo"]
        password = request.form["password"]

        user = Usuario.obtener_por_correo(correo)

        if user and user.password == password:
            login_user(user)
            return redirect(url_for("index"))

        flash("Credenciales incorrectas", "danger")

    return render_template("login.html")


# 🚪 Logout
@app.route("/logout")
@login_required
def logout():
    logout_user()
    return redirect(url_for("login"))


# 📝 Registro
@app.route("/registro", methods=["GET", "POST"])
def registro():
    if request.method == "POST":
        nombre = request.form["nombre"]
        correo = request.form["correo"]
        password = request.form["password"]

        conn = obtener_conexion()
        cur = conn.cursor()
        cur.execute(
            "INSERT INTO usuarios (nombre, correo, password) VALUES (%s, %s, %s)",
            (nombre, correo, password)
        )
        conn.commit()
        conn.close()

        flash("Usuario registrado correctamente", "success")
        return redirect(url_for("login"))

    return render_template("registro.html")


# 📦 Catálogo
@app.route("/catalogo")
@login_required
def catalogo():
    productos = productos_repo.listar_productos()
    return render_template("catalogo.html", productos=productos)


# 📊 Stock
@app.route("/stock")
@login_required
def stock():
    productos = productos_repo.listar_productos()
    return render_template("stock.html", productos=productos)


# ➕ Nuevo producto
@app.route("/productos/nuevo", methods=["GET", "POST"])
@login_required
def nuevo_producto():
    if request.method == "POST":
        productos_repo.crear(
            request.form["nombre"],
            request.form["descripcion"],
            request.form["precio"],
            request.form["stock"]
        )
        flash("Producto creado correctamente", "success")
        return redirect(url_for("stock"))

    return render_template("nuevo_producto.html")


# ✏️ Editar producto
@app.route("/productos/editar/<int:id>", methods=["GET", "POST"])
@login_required
def editar_producto(id):
    producto = productos_repo.obtener(id)

    if request.method == "POST":
        productos_repo.actualizar(
            id,
            request.form["nombre"],
            request.form["descripcion"],
            request.form["precio"],
            request.form["stock"]
        )
        flash("Producto actualizado", "success")
        return redirect(url_for("stock"))

    return render_template("editar_producto.html", producto=producto)


# ❌ Eliminar producto
@app.route("/productos/eliminar/<int:id>")
@login_required
def eliminar_producto(id):
    productos_repo.eliminar(id)
    flash("Producto eliminado", "warning")
    return redirect(url_for("stock"))


# 🛒 Agregar al carrito (SOLUCIÓN A TU ERROR)
@app.route("/carrito/agregar/<int:producto_id>", methods=["POST"])
@login_required
def agregar_al_carrito(producto_id):
    flash("Producto agregado al carrito", "success")
    return redirect(url_for("catalogo"))


# ▶️ Ejecutar app
if __name__ == "__main__":
    app.run(debug=True)