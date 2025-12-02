from database import db
from datetime import datetime

class Pedido(db.Model):
    __tablename__ = "pedidos"

    id = db.Column(db.Integer, primary_key=True)
    fecha = db.Column(db.DateTime, default=datetime.utcnow)

    total = db.Column(db.Float, default=0)

    # Relaciones
    cliente_id = db.Column(db.Integer, db.ForeignKey("clientes.id"), nullable=False)
    usuario_id = db.Column(db.Integer, db.ForeignKey("usuarios.id"), nullable=False)
    estado_id = db.Column(db.Integer, db.ForeignKey("estados.id"), nullable=False)

    # Relación con detalles
    detalles = db.relationship("DetallePedido", backref="pedido", cascade="all, delete")

    def __repr__(self):
        return f"<Pedido {self.id}>"
