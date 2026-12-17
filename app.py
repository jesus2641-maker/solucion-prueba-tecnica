import sqlite3
from datetime import date

from flask import Flask, flash, g, redirect, render_template, request, url_for

# Inicialización de la aplicación Flask (por defecto busca plantillas en templates/ y estáticos en static/)
app = Flask(__name__)
# Clave secreta requerida por Flask para firmar sesiones y mensajes flash
app.config["SECRET_KEY"] = "cambiar-en-produccion"
# Ruta del archivo SQLite donde se guardan las solicitudes
app.config["DATABASE"] = "solicitudes.db"

# Catálogos permitidos para validar estado y categoría de cada solicitud
ESTADOS = ["Pendiente", "En proceso", "Finalizada"]
CATEGORIAS = ["Hardware", "Software", "Acceso y permisos", "Compras", "Otros"]


def get_db():
    """Abre una conexión por petición y la reutiliza dentro de ella."""
    if "db" not in g:
        g.db = sqlite3.connect(app.config["DATABASE"])
        # Permite acceder a las columnas por nombre (como un diccionario) en lugar de solo por índice
        g.db.row_factory = sqlite3.Row
    return g.db


@app.teardown_appcontext
def cerrar_db(exc):
    """Cierra automáticamente la conexión a SQLite al finalizar cada petición HTTP."""
    db = g.pop("db", None)
    if db is not None:
        db.close()


def init_db():
    """Crea la tabla si no existe. Los datos persisten en solicitudes.db."""
    db = sqlite3.connect(app.config["DATABASE"])
    db.execute(
        """
        CREATE TABLE IF NOT EXISTS solicitudes (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            solicitante TEXT NOT NULL,
            descripcion TEXT NOT NULL,
            categoria TEXT NOT NULL,
            fecha TEXT NOT NULL,
            estado TEXT NOT NULL
        )
        """
    )
    db.commit()
    db.close()


def validar(form):
    """Valida los campos del formulario y devuelve una tupla (datos_limpios, lista_de_errores)."""
    campos = ["solicitante", "descripcion", "categoria", "fecha", "estado"]
    # Limpia espacios sobrantes al inicio y al final de cada campo recibido
    datos = {c: form.get(c, "").strip() for c in campos}
    errores = []

    if not datos["solicitante"]:
        errores.append("El nombre del solicitante es obligatorio.")
    if not datos["descripcion"]:
        errores.append("La descripción de la solicitud es obligatoria.")
    if datos["categoria"] not in CATEGORIAS:
        errores.append("Selecciona una categoría válida.")
    if not datos["fecha"]:
        errores.append("La fecha es obligatoria.")
    else:
        # Verifica que la fecha cumpla el formato ISO AAAA-MM-DD
        try:
            date.fromisoformat(datos["fecha"])
        except ValueError:
            errores.append("La fecha no tiene un formato válido (AAAA-MM-DD).")
    if datos["estado"] not in ESTADOS:
        errores.append("Selecciona un estado válido.")

    return datos, errores


@app.route("/")
def index():
    """Página principal: lista las solicitudes y permite buscar por solicitante o filtrar por estado."""
    q = request.args.get("q", "").strip()
    estado = request.args.get("estado", "").strip()

    # Construcción dinámica de la consulta usando parámetros (?) para prevenir inyección SQL
    sql = "SELECT * FROM solicitudes WHERE 1=1"
    params = []
    if q:
        sql += " AND solicitante LIKE ?"
        params.append(f"%{q}%")
    if estado in ESTADOS:
        sql += " AND estado = ?"
        params.append(estado)
    # Muestra primero las solicitudes más recientes
    sql += " ORDER BY fecha DESC, id DESC"

    solicitudes = get_db().execute(sql, params).fetchall()
    return render_template(
        "index.html",
        solicitudes=solicitudes,
        estados=ESTADOS,
        q=q,
        estado_filtro=estado,
    )


@app.route("/solicitudes/nueva", methods=["GET", "POST"])
def nueva():
    """Muestra el formulario de creación (GET) o registra una nueva solicitud tras validarla (POST)."""
    # Valores iniciales por defecto para el formulario vacío
    datos = {"solicitante": "", "descripcion": "", "categoria": "", "fecha": date.today().isoformat(), "estado": "Pendiente"}
    if request.method == "POST":
        datos, errores = validar(request.form)
        if errores:
            for e in errores:
                flash(e, "error")
        else:
            db = get_db()
            db.execute(
                "INSERT INTO solicitudes (solicitante, descripcion, categoria, fecha, estado) VALUES (?, ?, ?, ?, ?)",
                (datos["solicitante"], datos["descripcion"], datos["categoria"], datos["fecha"], datos["estado"]),
            )
            db.commit()
            flash("Solicitud registrada correctamente.", "ok")
            return redirect(url_for("index"))

    return render_template("form.html", datos=datos, categorias=CATEGORIAS, estados=ESTADOS, titulo="Nueva solicitud", accion=url_for("nueva"))


@app.route("/solicitudes/<int:sol_id>/editar", methods=["GET", "POST"])
def editar(sol_id):
    """Carga una solicitud existente para editarla (GET) o guarda los cambios realizados (POST)."""
    db = get_db()
    fila = db.execute("SELECT * FROM solicitudes WHERE id = ?", (sol_id,)).fetchone()
    if fila is None:
        flash("La solicitud no existe.", "error")
        return redirect(url_for("index"))

    # Convierte la fila de SQLite a diccionario para precargar el formulario
    datos = dict(fila)
    if request.method == "POST":
        datos, errores = validar(request.form)
        if errores:
            for e in errores:
                flash(e, "error")
        else:
            db.execute(
                "UPDATE solicitudes SET solicitante=?, descripcion=?, categoria=?, fecha=?, estado=? WHERE id=?",
                (datos["solicitante"], datos["descripcion"], datos["categoria"], datos["fecha"], datos["estado"], sol_id),
            )
            db.commit()
            flash("Solicitud actualizada.", "ok")
            return redirect(url_for("index"))

    return render_template("form.html", datos=datos, categorias=CATEGORIAS, estados=ESTADOS, titulo="Editar solicitud", accion=url_for("editar", sol_id=sol_id))


@app.route("/solicitudes/<int:sol_id>/estado", methods=["POST"])
def cambiar_estado(sol_id):
    """Actualiza únicamente el estado de una solicitud directamente desde el listado."""
    nuevo = request.form.get("estado", "")
    if nuevo not in ESTADOS:
        flash("Estado no válido.", "error")
    else:
        db = get_db()
        db.execute("UPDATE solicitudes SET estado = ? WHERE id = ?", (nuevo, sol_id))
        db.commit()
        flash("Estado actualizado.", "ok")
    return redirect(url_for("index"))


@app.route("/solicitudes/<int:sol_id>/eliminar", methods=["POST"])
def eliminar(sol_id):
    """Elimina una solicitud de la base de datos por su ID."""
    db = get_db()
    db.execute("DELETE FROM solicitudes WHERE id = ?", (sol_id,))
    db.commit()
    flash("Solicitud eliminada.", "ok")
    return redirect(url_for("index"))


# Punto de entrada: inicializa la base de datos y arranca el servidor de desarrollo en 127.0.0.1:5000
if __name__ == "__main__":
    init_db()
    app.run(debug=True)
