from flask import Blueprint, render_template, request, redirect, url_for, flash
from database import db
from models.producto_model import Producto
from models.categoria_model import Categoria
import os
from werkzeug.utils import secure_filename
from middlewares import acceso_empleado


producto_bp = Blueprint('producto', __name__, url_prefix="/productos")

# Carpeta de uploads (se crea si no existe)
UPLOAD_FOLDER = os.path.join('static', 'uploads')
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

# Listar productos
@producto_bp.route("/")
@acceso_empleado
def index():
    productos = Producto.query.all()
    return render_template("productos/index.html", productos=productos)

# Crear producto
@producto_bp.route("/create", methods=["GET", "POST"])
@acceso_empleado
def create():
    categorias = Categoria.query.all()
    if request.method == "POST":
        nombre = request.form["nombre"].strip()
        precio = float(request.form["precio"])
        descripcion = request.form.get("descripcion")
        stock = int(request.form.get("stock", 0))
        categoria_id = int(request.form["categoria_id"])

        # Manejar imagen
        imagen_file = request.files.get("imagen")
        imagen_filename = None
        if imagen_file and imagen_file.filename != "":
            imagen_filename = secure_filename(imagen_file.filename)
            imagen_path = os.path.join(UPLOAD_FOLDER, imagen_filename)
            imagen_file.save(imagen_path)

        producto = Producto(
            nombre=nombre,
            precio=precio,
            descripcion=descripcion,
            stock=stock,
            categoria_id=categoria_id,
            imagen=imagen_filename
        )
        db.session.add(producto)
        db.session.commit()
        flash("Producto creado correctamente", "success")
        return redirect(url_for("producto.index"))

    return render_template("productos/create.html", categorias=categorias)

# Editar producto
@producto_bp.route("/edit/<int:id>", methods=["GET", "POST"])
@acceso_empleado
def edit(id):
    producto = Producto.query.get_or_404(id)
    categorias = Categoria.query.all()
    if request.method == "POST":
        producto.nombre = request.form["nombre"].strip()
        producto.precio = float(request.form["precio"])
        producto.descripcion = request.form.get("descripcion")
        producto.stock = int(request.form.get("stock", 0))
        producto.categoria_id = int(request.form["categoria_id"])

        # Manejar nueva imagen
        imagen_file = request.files.get("imagen")
        if imagen_file and imagen_file.filename != "":
            imagen_filename = secure_filename(imagen_file.filename)
            imagen_path = os.path.join(UPLOAD_FOLDER, imagen_filename)
            imagen_file.save(imagen_path)
            producto.imagen = imagen_filename

        db.session.commit()
        flash("Producto actualizado correctamente", "success")
        return redirect(url_for("producto.index"))

    return render_template("productos/edit.html", producto=producto, categorias=categorias)

# Eliminar producto

@producto_bp.route("/delete/<int:id>", methods=["POST"])
@acceso_empleado
def delete(id):
    producto = Producto.query.get_or_404(id)
    db.session.delete(producto)
    db.session.commit()
    flash("Producto eliminado correctamente", "success")
    return redirect(url_for("producto.index"))
