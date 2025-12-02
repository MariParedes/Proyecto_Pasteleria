from functools import wraps
from flask import session, redirect, url_for, flash, request

def acceso_empleado(f):
    @wraps(f)
    def wrapper(*args, **kwargs):
        rol = session.get("usuario_rol")

        # Si no hay sesión
        if not rol:
            flash("Debes iniciar sesión.", "warning")
            return redirect(url_for("auth.login"))

        # SI ES EMPLEADO → solo permitimos cliente y pedido
        if rol == "EMPLEADO":
            blueprint_actual = request.blueprint  # nombre del blueprint

            # Blueprints permitidos
            permitidos = ["cliente", "pedido"]

            if blueprint_actual not in permitidos:
                flash("Acceso no autorizado para empleados.", "danger")
                return redirect(url_for("home"))

        return f(*args, **kwargs)
    return wrapper
