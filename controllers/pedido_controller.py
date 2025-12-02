from flask import Blueprint, render_template, request, redirect, url_for, flash
from datetime import datetime

from database import db
from models.pedido_model import Pedido
from models.detalle_pedido_model import DetallePedido
from models.producto_model import Producto
from models.cliente_model import Cliente
from models.estado_model import EstadoPedido
from models.usuario_model import Usuario

pedido_bp = Blueprint("pedido", __name__, url_prefix="/pedidos")





# ================================
#   LISTAR PEDIDOS
# ================================
@pedido_bp.route("/")
def index():
    pedidos = Pedido.query.all()
    return render_template("pedidos/index.html", pedidos=pedidos)


# ================================
#   FORMULARIO CREAR PEDIDO
# ================================
@pedido_bp.route("/crear")
def crear():
    clientes = Cliente.query.all()
    estados = EstadoPedido.query.all()
    usuarios = Usuario.query.all()
    productos = Producto.query.all()

    return render_template(
        "pedidos/crear.html",
        clientes=clientes,
        estados=estados,
        usuarios=usuarios,
        productos=productos,
    )


# ================================
#   GUARDAR PEDIDO
# ================================
@pedido_bp.route("/guardar", methods=["POST"])
def guardar():
    fecha = datetime.now()
    cliente_id = request.form["cliente_id"]
    estado_id = request.form["estado_id"]
    usuario_id = request.form["usuario_id"]

    pedido = Pedido(
        fecha=fecha,
        cliente_id=cliente_id,
        estado_id=estado_id,
        usuario_id=usuario_id,
        total=0
    )

    db.session.add(pedido)
    db.session.commit()

    flash("Pedido creado. Ahora agrega los productos.", "success")

    return redirect(url_for("pedido.detalles", pedido_id=pedido.id))


# ================================
#   AGREGAR DETALLES AL PEDIDO
# ================================
@pedido_bp.route("/detalles/<int:pedido_id>")
def detalles(pedido_id):
    pedido = Pedido.query.get_or_404(pedido_id)
    productos = Producto.query.all()
    detalles = DetallePedido.query.filter_by(pedido_id=pedido_id).all()

    return render_template(
        "pedidos/detalles.html",
        pedido=pedido,
        productos=productos,
        detalles=detalles,
    )


# ================================
#   GUARDAR DETALLE
# ================================
@pedido_bp.route("/detalles/agregar", methods=["POST"])
def agregar_detalle():
    pedido_id = request.form["pedido_id"]
    producto_id = request.form["producto_id"]
    cantidad = int(request.form["cantidad"])

    producto = Producto.query.get(producto_id)
    subtotal = cantidad * producto.precio

    detalle = DetallePedido(
        cantidad=cantidad,
        subtotal=subtotal,
        pedido_id=pedido_id,
        producto_id=producto_id
    )

    db.session.add(detalle)

    # Actualizar total del pedido
    pedido = Pedido.query.get(pedido_id)
    pedido.total += subtotal

    db.session.commit()

    flash("Producto agregado al pedido", "success")
    return redirect(url_for("pedido.detalles", pedido_id=pedido_id))


# ================================
#   ELIMINAR DETALLE
# ================================
@pedido_bp.route("/detalles/eliminar/<int:id>")
def eliminar_detalle(id):
    detalle = DetallePedido.query.get_or_404(id)
    pedido_id = detalle.pedido_id

    pedido = Pedido.query.get(pedido_id)
    pedido.total -= detalle.subtotal

    db.session.delete(detalle)
    db.session.commit()

    flash("Detalle eliminado", "warning")
    return redirect(url_for("pedido.detalles", pedido_id=pedido_id))


# ================================
#   CAMBIAR ESTADO DEL PEDIDO
# ================================
@pedido_bp.route("/estado/<int:id>", methods=["POST"])
def cambiar_estado(id):
    pedido = Pedido.query.get_or_404(id)
    nuevo_estado = request.form["estado_id"]

    pedido.estado_id = nuevo_estado
    db.session.commit()

    flash("Estado del pedido actualizado", "success")
    return redirect(url_for("pedido.index"))


# ================================
#   ELIMINAR PEDIDO
# ================================
@pedido_bp.route("/eliminar/<int:id>")
def eliminar(id):
    pedido = Pedido.query.get_or_404(id)

    # Eliminar detalles primero
    for d in pedido.detalles:
        db.session.delete(d)

    db.session.delete(pedido)
    db.session.commit()

    flash("Pedido eliminado", "danger")
    return redirect(url_for("pedido.index"))
