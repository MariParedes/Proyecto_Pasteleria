from flask import Blueprint, render_template, request, redirect, url_for, session, flash
from models.usuario_model import Usuario

auth_bp = Blueprint('auth', __name__)

@auth_bp.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        email = request.form['email']
        password = request.form['password']

        usuario = Usuario.query.filter_by(email=email).first()

        if usuario and usuario.check_password(password):

            # Guardar datos del usuario en sesión
            session['user_id'] = usuario.id
            session['user_name'] = usuario.nombre
            
            # IMPORTANTE 👉 Guardar el nombre del rol
            session['usuario_rol'] = usuario.rol.nombre   # "ADMIN" o "EMPLEADO"

            flash('Bienvenido, ' + usuario.nombre, 'success')
            return redirect(url_for('home'))

        else:
            flash('Email o contraseña incorrecta', 'danger')
            return redirect(url_for('auth.login'))

    return render_template('login.html')

@auth_bp.route('/logout')
def logout():
    session.clear()
    return redirect(url_for('home'))
