from database import db

class Cliente(db.Model):
    __tablename__ = "clientes"

    id = db.Column(db.Integer, primary_key=True)
    nombre = db.Column(db.String(120), nullable=False)
    telefono = db.Column(db.String(20))
    email = db.Column(db.String(120))
    direccion = db.Column(db.String(200))

    # Relación con Pedido
    pedidos = db.relationship("Pedido", backref="cliente", lazy=True)

    def __init__(self, nombre, telefono=None, email=None, direccion=None):
        self.nombre = nombre
        self.telefono = telefono
        self.email = email
        self.direccion = direccion

    def __repr__(self):
        return f"<Cliente {self.nombre}>"
