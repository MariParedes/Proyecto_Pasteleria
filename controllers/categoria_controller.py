from flask import Blueprint, render_template, request, redirect, url_for, flash
from database import db
from models.categoria_model import Categoria

categoria_bp = Blueprint('categoria', __name__, url_prefix="/categorias")

# LISTAR
@categoria_bp.route("/")
def index():
    categorias = Categoria.query.all()
    return render_template("categorias/index.html", categorias=categorias)

# CREAR
@categoria_bp.route('/create', methods=['GET', 'POST'])
def create():
    if request.method == 'POST':
        nombre = request.form['nombre']

        nueva = Categoria(nombre=nombre)
        db.session.add(nueva)
        db.session.commit()

        flash("Categoría creada correctamente", "success")
        return redirect(url_for('categoria.index'))

    return render_template('categorias/create.html')

# EDITAR
@categoria_bp.route('/edit/<int:id>', methods=['GET', 'POST'])
def edit(id):
    categoria = Categoria.query.get_or_404(id)

    if request.method == 'POST':
        categoria.nombre = request.form['nombre']
        db.session.commit()

        flash("Categoría actualizada correctamente", "success")
        return redirect(url_for('categoria.index'))

    return render_template('categorias/edit.html', categoria=categoria)

# ELIMINAR
@categoria_bp.route('/delete/<int:id>', methods=['POST'])
def delete(id):
    categoria = Categoria.query.get_or_404(id)
    db.session.delete(categoria)
    db.session.commit()

    flash("Categoría eliminada correctamente", "success")
    return redirect(url_for('categoria.index'))
