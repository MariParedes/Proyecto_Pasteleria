from database import db

class Producto(db.Model):
    __tablename__ = "productos"

    id = db.Column(db.Integer, primary_key=True)
    nombre = db.Column(db.String(120), nullable=False)
    precio = db.Column(db.Float, nullable=False)
    descripcion = db.Column(db.String(200))
    imagen = db.Column(db.String(200))
    stock = db.Column(db.Integer, default=0)

    categoria_id = db.Column(db.Integer, db.ForeignKey("categorias.id"), nullable=False)

    detalles = db.relationship("DetallePedido", backref="producto", lazy=True)
