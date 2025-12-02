from flask import Blueprint, render_template, request, redirect, url_for
from database import db
from models.cliente_model import Cliente

cliente_bp = Blueprint('cliente', __name__, url_prefix='/clientes')

# Listar todos los clientes
@cliente_bp.route('/')
def index():
    clientes = Cliente.query.all()
    return render_template('clientes/index.html', clientes=clientes)

# Crear nuevo cliente
@cliente_bp.route('/create', methods=['GET', 'POST'])
def create():
    if request.method == 'POST':
        nombre = request.form['nombre']
        telefono = request.form.get('telefono')
        email = request.form.get('email')
        direccion = request.form.get('direccion')

        nuevo_cliente = Cliente(nombre, telefono, email, direccion)
        db.session.add(nuevo_cliente)
        db.session.commit()
        return redirect(url_for('cliente.index'))
    return render_template('clientes/create.html')

# Editar cliente
@cliente_bp.route('/edit/<int:id>', methods=['GET', 'POST'])
def edit(id):
    cliente = Cliente.query.get_or_404(id)
    if request.method == 'POST':
        cliente.nombre = request.form['nombre']
        cliente.telefono = request.form.get('telefono')
        cliente.email = request.form.get('email')
        cliente.direccion = request.form.get('direccion')

        db.session.commit()
        return redirect(url_for('cliente.index'))
    return render_template('clientes/edit.html', cliente=cliente)

# Eliminar cliente
@cliente_bp.route('/delete/<int:id>', methods=['POST'])
def delete(id):
    cliente = Cliente.query.get_or_404(id)
    db.session.delete(cliente)
    db.session.commit()
    return redirect(url_for('cliente.index'))
