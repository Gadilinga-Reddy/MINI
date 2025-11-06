from flask import Blueprint, render_template
from flask_login import login_required, current_user
from models import Child, Parent, Staff

dashboard_bp = Blueprint('dashboard', __name__)

@dashboard_bp.route('/admin', endpoint='admin')
@login_required
def admin_dashboard():
    return render_template('admin.html', user=current_user)

@dashboard_bp.route('/parent', endpoint='parent')
@login_required
def parent_dashboard():
    parent = current_user.parent_profile
    children = parent.children if parent else []
    return render_template('parent.html', parent=parent, children=children)

@dashboard_bp.route('/staff', endpoint='staff')
@login_required
def staff_dashboard():
    staff = current_user.staff_profile
    return render_template('staff.html', staff=staff)