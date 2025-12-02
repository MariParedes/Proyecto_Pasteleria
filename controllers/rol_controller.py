# controllers/rol_controller.py
from flask import Blueprint, render_template, request, redirect, url_for, flash
from database import db
from models.rol_model import Rol

rol_bp = Blueprint('rol', __name__, url_prefix="/roles")

# Listar todos los roles
@rol_bp.route("/")
def index():
    roles = Rol.query.all()
    return render_template("roles/index.html", roles=roles)

# Crear un nuevo rol
@rol_bp.route("/create", methods=["GET", "POST"])
def create():
    if request.method == "POST":
        nombre = request.form["nombre"].strip()
        if nombre:
            if Rol.query.filter_by(nombre=nombre).first():
                flash("El rol ya existe", "warning")
            else:
                nuevo_rol = Rol(nombre=nombre)
                db.session.add(nuevo_rol)
                db.session.commit()
                flash("Rol creado exitosamente", "success")
                return redirect(url_for("rol.index"))
        else:
            flash("El nombre del rol no puede estar vacío", "danger")
    return render_template("roles/create.html")

# Editar un rol
@rol_bp.route("/edit/<int:id>", methods=["GET", "POST"])
def edit(id):
    rol = Rol.query.get_or_404(id)
    if request.method == "POST":
        nombre = request.form["nombre"].strip()
        if nombre:
            rol.nombre = nombre
            db.session.commit()
            flash("Rol actualizado exitosamente", "success")
            return redirect(url_for("rol.index"))
        else:
            flash("El nombre del rol no puede estar vacío", "danger")
    return render_template("roles/edit.html", rol=rol)

# Eliminar un rol
@rol_bp.route("/delete/<int:id>", methods=["POST"])
def delete(id):
    rol = Rol.query.get_or_404(id)
    if rol.usuarios:
        flash("No se puede eliminar un rol que tiene usuarios asignados", "danger")
    else:
        db.session.delete(rol)
        db.session.commit()
        flash("Rol eliminado exitosamente", "success")
    return redirect(url_for("rol.index"))
