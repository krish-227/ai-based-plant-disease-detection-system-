from flask import Blueprint, render_template, request, redirect, url_for, flash
from flask_login import login_required, current_user
from datetime import datetime
from app import db
from app.models.models import Consultation, Notification, User

expert = Blueprint('expert', __name__)

@expert.route('/request', methods=['GET', 'POST'])
@login_required
def request_consultation():
    if request.method == 'POST':
        consultation = Consultation(
            farmer_id=current_user.id,
            prediction_id=request.form.get('prediction_id', type=int),
            message=request.form.get('message')
        )
        db.session.add(consultation)

        experts = User.query.filter_by(role='expert', is_active=True).all()
        for exp in experts:
            notif = Notification(
                user_id=exp.id,
                title='New Consultation Request',
                message=f'Farmer {current_user.full_name or current_user.username} needs your help.',
                notification_type='consultation'
            )
            db.session.add(notif)

        db.session.commit()
        flash('Consultation request sent to experts.', 'success')
        return redirect(url_for('expert.my_consultations'))

    return render_template('expert/request.html')

@expert.route('/my-consultations')
@login_required
def my_consultations():
    if current_user.role == 'expert':
        consultations = Consultation.query.filter_by(status='pending').all()
    else:
        consultations = Consultation.query.filter_by(farmer_id=current_user.id)\
            .order_by(Consultation.created_at.desc()).all()
    return render_template('expert/consultations.html', consultations=consultations)

@expert.route('/respond/<int:consultation_id>', methods=['POST'])
@login_required
def respond(consultation_id):
    if current_user.role not in ['expert', 'admin']:
        flash('Access denied.', 'danger')
        return redirect(url_for('main.dashboard'))

    consultation = Consultation.query.get_or_404(consultation_id)
    consultation.expert_id = current_user.id
    consultation.expert_response = request.form.get('response')
    consultation.status = 'responded'
    consultation.responded_at = datetime.utcnow()

    notif = Notification(
        user_id=consultation.farmer_id,
        title='Expert Response Received',
        message=f'An expert has responded to your consultation request.',
        notification_type='consultation'
    )
    db.session.add(notif)
    db.session.commit()
    flash('Response sent successfully.', 'success')
    return redirect(url_for('expert.my_consultations'))
