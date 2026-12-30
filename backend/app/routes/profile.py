from flask import Blueprint, render_template, request, redirect, url_for, flash
from flask_login import login_required, current_user
from app import db

profile = Blueprint('profile', __name__)

@profile.route('/')
@login_required
def view():
    return render_template('main/profile.html')

@profile.route('/edit', methods=['POST'])
@login_required
def edit():
    current_user.full_name = request.form.get('full_name')
    current_user.phone = request.form.get('phone')
    current_user.farm_location = request.form.get('farm_location')
    current_user.farm_size = request.form.get('farm_size')
    db.session.commit()
    flash('Profile updated successfully.', 'success')
    return redirect(url_for('profile.view'))
