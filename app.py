from flask import Flask, session, redirect, url_for, render_template, render_template
from database import db   # Importamos el db
from controllers import cliente_controller  # Importa tus blueprints
from controllers.usuario_controller import usuario_bp
from controllers.rol_controller import rol_bp
from controllers.producto_controller import producto_bp
from controllers.categoria_controller import categoria_bp

from controllers import pedido_controller
from controllers.auth_controller import auth_bp
from models.rol_model import Rol
from models.categoria_model import Categoria
from models.producto_model import Producto

app = Flask(__name__)

app.secret_key = "clave_super_secreta_2025"
# Configurar la base de datos (SQLite en este ejemplo)
app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///ventas.db"
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

# Inicializamos la BD
db.init_app(app)

# Registrar blueprints
app.register_blueprint(cliente_controller.cliente_bp)
app.register_blueprint(pedido_controller.pedido_bp)
app.register_blueprint(usuario_bp)
app.register_blueprint(rol_bp)
app.register_blueprint(producto_bp)
app.register_blueprint(auth_bp)

with app.app_context():
    db.create_all()

    # Crear roles iniciales si no existen
    if not Rol.query.first():
        roles_iniciales = ['Admin', 'Empleado']
        for nombre_rol in roles_iniciales:
            rol = Rol(nombre=nombre_rol)
            db.session.add(rol)
        db.session.commit()
        print("Roles iniciales creados: Admin y Empleado")
    
    #crear categorias iniciales si no existen 
    if not Categoria.query.first():
        categorias_iniciales = ['Pasteles', 'Galletas', 'Panadería', 'Bebidas', 'Tartas']
        for nombre in categorias_iniciales:
            cat = Categoria(nombre=nombre)
            db.session.add(cat)
        db.session.commit()
        print("Categorías iniciales creadas")
        
        


        

@app.route("/")
def home():
    return render_template("home.html")


@app.route('/contacto')
def contacto():
    return render_template('contacto.html')

# Vista pública de productos (solo mostrar)
@app.route("/catalogo")
def catalogo():
    productos = Producto.query.all()
    return render_template("productos/catalogo.html", productos=productos)

@app.route('/productos_destacados')
def productos_destacados():
    # Trae los productos que quieras mostrar
    # Si quieres todos: Producto.query.all()
    # Si quieres destacados, agrega un campo "destacado" en tu modelo y filtra:
    # productos = Producto.query.filter_by(destacado=True).all()
    productos = Producto.query.all()
    return render_template('productos_destacados.html', productos=productos)
# Crear tablas
with app.app_context():
    db.create_all()

if __name__ == "__main__":
    app.run(debug=True)
