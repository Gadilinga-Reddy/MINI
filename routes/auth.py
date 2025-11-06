from flask import Blueprint, request, redirect, url_for, render_template, flash
from flask_login import login_user, logout_user
from werkzeug.security import check_password_hash
from models import db, User

auth_bp = Blueprint('auth', __name__)

@auth_bp.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']
        user = User.query.filter_by(username=username).first()

        if user and check_password_hash(user.password, password):
            login_user(user)
            if user.role in ['admin', 'parent', 'staff']:
                return redirect(url_for(user.role))  # Matches endpoint names in dashboard.py
            else:
                flash('Invalid role assigned to user.')
        else:
            flash('Invalid credentials. Please try again.')

    return render_template('login.html')

@auth_bp.route('/logout')
def logout():
    logout_user()
    return redirect(url_for('auth.login'))