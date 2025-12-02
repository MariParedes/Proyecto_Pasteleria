from database import db
from app import app
from models.estado_model import EstadoPedido

with app.app_context():
    estados = [
        "Pendiente",
        "En preparación",
        "Listo",
        "Entregado",
        "Cancelado"
    ]

    for nombre in estados:
        existe = EstadoPedido.query.filter_by(nombre=nombre).first()
        if not existe:
            nuevo_estado = EstadoPedido(nombre=nombre)
            db.session.add(nuevo_estado)

    db.session.commit()
    print("🌟 Estados insertados correctamente.")
