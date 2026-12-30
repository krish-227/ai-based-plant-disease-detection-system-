import os
import uuid
from flask import Blueprint, render_template, request, redirect, url_for, flash, current_app, jsonify
from flask_login import login_required, current_user
from app import db
from app.models.models import Prediction, Disease, Notification
from app.ml.predict import predict_disease
from werkzeug.utils import secure_filename

prediction = Blueprint('prediction', __name__)

ALLOWED_EXTENSIONS = {'png', 'jpg', 'jpeg'}

def allowed_file(filename):
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS

@prediction.route('/upload', methods=['GET', 'POST'])
@login_required
def upload():
    if request.method == 'POST':
        if 'image' not in request.files:
            flash('No image selected.', 'danger')
            return redirect(request.url)

        file = request.files['image']
        if file.filename == '':
            flash('No image selected.', 'danger')
            return redirect(request.url)

        if not allowed_file(file.filename):
            flash('Invalid file type. Only PNG, JPG, JPEG allowed.', 'danger')
            return redirect(request.url)

        filename = str(uuid.uuid4()) + '_' + secure_filename(file.filename)
        upload_path = os.path.join(current_app.root_path, current_app.config['UPLOAD_FOLDER'])
        os.makedirs(upload_path, exist_ok=True)
        filepath = os.path.join(upload_path, filename)
        file.save(filepath)

        result = predict_disease(filepath)

        new_prediction = Prediction(
            user_id=current_user.id,
            image_path=filename,
            plant_name=result.get('plant_name'),
            disease_name=result.get('disease_name'),
            confidence_score=result.get('confidence'),
            is_healthy=result.get('is_healthy', False),
            model_label=result.get('label')
        )
        db.session.add(new_prediction)

        notif = Notification(
            user_id=current_user.id,
            title='Prediction Complete',
            message=f'Your plant image has been analyzed. Result: {result.get("disease_name")}',
            notification_type='prediction'
        )
        db.session.add(notif)
        db.session.commit()

        return redirect(url_for('prediction.result', prediction_id=new_prediction.id))

    return render_template('main/upload.html')


@prediction.route('/result/<int:prediction_id>')
@login_required
def result(prediction_id):
    pred = Prediction.query.get_or_404(prediction_id)
    disease_info = Disease.query.filter_by(model_label=pred.model_label).first()
    return render_template('main/result.html', pred=pred, disease_info=disease_info)


@prediction.route('/history')
@login_required
def history():
    page = request.args.get('page', 1, type=int)
    predictions = Prediction.query.filter_by(user_id=current_user.id)\
        .order_by(Prediction.created_at.desc()).paginate(page=page, per_page=10)
    return render_template('main/history.html', predictions=predictions)


@prediction.route('/feedback/<int:prediction_id>', methods=['POST'])
@login_required
def submit_feedback(prediction_id):
    from app.models.models import Feedback
    pred = Prediction.query.get_or_404(prediction_id)
    rating = request.form.get('rating', type=int)
    comment = request.form.get('comment')
    is_correct = request.form.get('is_correct') == 'true'

    feedback = Feedback(
        prediction_id=prediction_id,
        user_id=current_user.id,
        rating=rating,
        comment=comment,
        is_correct=is_correct
    )
    db.session.add(feedback)
    db.session.commit()
    flash('Feedback submitted. Thank you!', 'success')
    return redirect(url_for('prediction.result', prediction_id=prediction_id))
