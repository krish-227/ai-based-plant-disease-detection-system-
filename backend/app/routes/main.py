from flask import Blueprint, render_template, redirect, url_for
from flask_login import login_required, current_user
from app.models.models import Prediction, Plant, Disease, Notification

main = Blueprint('main', __name__)

@main.route('/')
def index():
    if current_user.is_authenticated:
        return redirect(url_for('main.dashboard'))
    return render_template('main/index.html')

@main.route('/dashboard')
@login_required
def dashboard():
    recent_predictions = Prediction.query.filter_by(user_id=current_user.id)\
        .order_by(Prediction.created_at.desc()).limit(5).all()
    total_predictions = Prediction.query.filter_by(user_id=current_user.id).count()
    unread_notifications = Notification.query.filter_by(user_id=current_user.id, is_read=False).count()
    plants = Plant.query.all()
    return render_template('main/dashboard.html',
                           recent_predictions=recent_predictions,
                           total_predictions=total_predictions,
                           unread_notifications=unread_notifications,
                           plants=plants)

@main.route('/plants')
@login_required
def plants():
    all_plants = Plant.query.all()
    return render_template('main/plants.html', plants=all_plants)

@main.route('/plants/<int:plant_id>')
@login_required
def plant_detail(plant_id):
    plant = Plant.query.get_or_404(plant_id)
    diseases = Disease.query.filter_by(plant_id=plant_id).all()
    return render_template('main/plant_detail.html', plant=plant, diseases=diseases)

@main.route('/disease/<int:disease_id>')
@login_required
def disease_detail(disease_id):
    disease = Disease.query.get_or_404(disease_id)
    return render_template('main/disease_detail.html', disease=disease)
