from flask import Blueprint, render_template, request, redirect, url_for, flash
from database import db
from models.usuario_model import Usuario
from models.rol_model import Rol
from middlewares import acceso_empleado

usuario_bp = Blueprint('usuario', __name__, url_prefix="/usuarios")

# Listar usuarios (solo ADMIN)
@usuario_bp.route("/")
@acceso_empleado
def index():
    usuarios = Usuario.query.all()
    return render_template("usuarios/index.html", usuarios=usuarios)

# Crear usuario (solo ADMIN)
@usuario_bp.route("/create", methods=["GET", "POST"])
@acceso_empleado
def create():
    roles = Rol.query.all()
    if request.method == "POST":
        nombre = request.form["nombre"].strip()
        email = request.form["email"].strip()
        password = request.form["password"].strip()
        rol_id = request.form["rol_id"]

        if not (nombre and email and password and rol_id):
            flash("Todos los campos son obligatorios", "danger")
        elif Usuario.query.filter_by(email=email).first():
            flash("El email ya está registrado", "warning")
        else:
            usuario = Usuario(nombre=nombre, email=email, rol_id=rol_id)
            usuario.set_password(password)
            db.session.add(usuario)
            db.session.commit()
            flash("Usuario creado correctamente", "success")
            return redirect(url_for("usuario.index"))

    return render_template("usuarios/create.html", roles=roles)

# Editar usuario (solo ADMIN)
@usuario_bp.route("/edit/<int:id>", methods=["GET", "POST"])
@acceso_empleado
def edit(id):
    usuario = Usuario.query.get_or_404(id)
    roles = Rol.query.all()
    if request.method == "POST":
        usuario.nombre = request.form["nombre"].strip()
        usuario.email = request.form["email"].strip()
        usuario.rol_id = request.form["rol_id"]

        password = request.form.get("password")
        if password:
            usuario.set_password(password)

        db.session.commit()
        flash("Usuario actualizado correctamente", "success")
        return redirect(url_for("usuario.index"))

    return render_template("usuarios/edit.html", usuario=usuario, roles=roles)

# Eliminar usuario (solo ADMIN)
@usuario_bp.route("/delete/<int:id>", methods=["POST"])
@acceso_empleado
def delete(id):
    usuario = Usuario.query.get_or_404(id)
    db.session.delete(usuario)
    db.session.commit()
    flash("Usuario eliminado correctamente", "success")
    return redirect(url_for("usuario.index"))
