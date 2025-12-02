from database import db

class EstadoPedido(db.Model):
    __tablename__ = "estados"

    id = db.Column(db.Integer, primary_key=True)
    nombre = db.Column(db.String(50), nullable=False, unique=True)

    pedidos = db.relationship("Pedido", backref="estado", lazy=True)

    def __repr__(self):
        return f"<Estado {self.nombre}>"
