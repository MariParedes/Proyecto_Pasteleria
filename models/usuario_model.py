from database import db
from werkzeug.security import generate_password_hash, check_password_hash
from models.rol_model import Rol
class Usuario(db.Model):
    __tablename__ = "usuarios"

    id = db.Column(db.Integer, primary_key=True)
    nombre = db.Column(db.String(100), nullable=False)
    email = db.Column(db.String(120), unique=True, nullable=False)
    password_hash = db.Column(db.String(200), nullable=False)  # cambiado a password_hash

    rol_id = db.Column(db.Integer, db.ForeignKey("roles.id"), nullable=False)
    rol = db.relationship("Rol", backref="usuarios_rel", lazy=True)  # asegúrate de que exista
    pedidos = db.relationship("Pedido", backref="usuario", lazy=True)

    # Método para asignar la contraseña hasheada
    def set_password(self, password):
        self.password_hash = generate_password_hash(password)

    # Método para verificar la contraseña
    def check_password(self, password):
        return check_password_hash(self.password_hash, password)
