from flask import Blueprint, render_template
from flask_login import login_required

dashboard_bp = Blueprint('dashboard', __name__)

@dashboard_bp.route('/admin')
@login_required
def admin_dashboard():
    return render_template('admin.html')

@dashboard_bp.route('/parent')
@login_required
def parent_dashboard():
    return render_template('parent.html')

@dashboard_bp.route('/staff')
@login_required
def staff_dashboard():
    return render_template('staff.html')