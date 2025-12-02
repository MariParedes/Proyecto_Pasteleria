from database import db

class InventarioMovimiento(db.Model):
    __tablename__ = "inventario_movimientos"

    id = db.Column(db.Integer, primary_key=True)
    tipo = db.Column(db.String(20), nullable=False)  # entrada o salida
    cantidad = db.Column(db.Integer, nullable=False)
    fecha = db.Column(db.DateTime, nullable=False)

    producto_id = db.Column(db.Integer, db.ForeignKey("productos.id"), nullable=False)
