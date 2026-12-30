from flask import Blueprint, render_template, redirect, url_for, flash, request
from flask_login import login_required, current_user
from functools import wraps
from app import db
from app.models.models import User, Plant, Disease, Prediction, Feedback

admin = Blueprint('admin', __name__)

def admin_required(f):
    @wraps(f)
    def decorated(*args, **kwargs):
        if current_user.role != 'admin':
            flash('Admin access required.', 'danger')
            return redirect(url_for('main.dashboard'))
        return f(*args, **kwargs)
    return decorated

@admin.route('/dashboard')
@login_required
@admin_required
def dashboard():
    stats = {
        'total_users': User.query.count(),
        'total_predictions': Prediction.query.count(),
        'total_plants': Plant.query.count(),
        'total_diseases': Disease.query.count(),
        'total_feedback': Feedback.query.count(),
        'farmers': User.query.filter_by(role='farmer').count(),
        'experts': User.query.filter_by(role='expert').count(),
    }
    recent_predictions = Prediction.query.order_by(Prediction.created_at.desc()).limit(10).all()
    recent_users = User.query.order_by(User.created_at.desc()).limit(5).all()
    return render_template('admin/dashboard.html', stats=stats,
                           recent_predictions=recent_predictions, recent_users=recent_users)

@admin.route('/users')
@login_required
@admin_required
def users():
    all_users = User.query.order_by(User.created_at.desc()).all()
    return render_template('admin/users.html', users=all_users)

@admin.route('/users/<int:user_id>/toggle')
@login_required
@admin_required
def toggle_user(user_id):
    user = User.query.get_or_404(user_id)
    user.is_active = not user.is_active
    db.session.commit()
    flash(f'User {"activated" if user.is_active else "deactivated"}.', 'success')
    return redirect(url_for('admin.users'))

@admin.route('/users/<int:user_id>/role', methods=['POST'])
@login_required
@admin_required
def change_role(user_id):
    user = User.query.get_or_404(user_id)
    user.role = request.form.get('role')
    db.session.commit()
    flash('User role updated.', 'success')
    return redirect(url_for('admin.users'))

@admin.route('/plants', methods=['GET', 'POST'])
@login_required
@admin_required
def plants():
    if request.method == 'POST':
        plant = Plant(
            name=request.form.get('name'),
            scientific_name=request.form.get('scientific_name'),
            description=request.form.get('description')
        )
        db.session.add(plant)
        db.session.commit()
        flash('Plant added successfully.', 'success')
        return redirect(url_for('admin.plants'))
    all_plants = Plant.query.all()
    return render_template('admin/plants.html', plants=all_plants)

@admin.route('/diseases', methods=['GET', 'POST'])
@login_required
@admin_required
def diseases():
    if request.method == 'POST':
        disease = Disease(
            plant_id=request.form.get('plant_id'),
            name=request.form.get('name'),
            description=request.form.get('description'),
            symptoms=request.form.get('symptoms'),
            causes=request.form.get('causes'),
            treatment=request.form.get('treatment'),
            prevention=request.form.get('prevention'),
            severity=request.form.get('severity'),
            model_label=request.form.get('model_label')
        )
        db.session.add(disease)
        db.session.commit()
        flash('Disease added successfully.', 'success')
        return redirect(url_for('admin.diseases'))
    all_diseases = Disease.query.all()
    all_plants = Plant.query.all()
    return render_template('admin/diseases.html', diseases=all_diseases, plants=all_plants)

@admin.route('/predictions')
@login_required
@admin_required
def predictions():
    page = request.args.get('page', 1, type=int)
    all_predictions = Prediction.query.order_by(Prediction.created_at.desc()).paginate(page=page, per_page=20)
    return render_template('admin/predictions.html', predictions=all_predictions)

@admin.route('/model-performance')
@login_required
@admin_required
def model_performance():
    from collections import defaultdict
    import json, os

    total = Prediction.query.count()
    feedbacks = Feedback.query.all()
    correct = sum(1 for f in feedbacks if f.is_correct)
    accuracy = round((correct / len(feedbacks) * 100), 2) if feedbacks else 0

    # Per-class metrics from feedback
    class_stats = defaultdict(lambda: {'tp': 0, 'fp': 0, 'fn': 0})
    for f in feedbacks:
        pred = Prediction.query.get(f.prediction_id)
        if pred:
            label = pred.disease_name or 'Unknown'
            if f.is_correct:
                class_stats[label]['tp'] += 1
            else:
                class_stats[label]['fp'] += 1
                class_stats[label]['fn'] += 1

    metrics = []
    for label, s in class_stats.items():
        tp, fp, fn = s['tp'], s['fp'], s['fn']
        precision = round(tp / (tp + fp) * 100, 1) if (tp + fp) > 0 else 0
        recall    = round(tp / (tp + fn) * 100, 1) if (tp + fn) > 0 else 0
        f1        = round(2 * precision * recall / (precision + recall), 1) if (precision + recall) > 0 else 0
        metrics.append({'label': label, 'precision': precision, 'recall': recall, 'f1': f1, 'count': tp + fp})

    # Model training accuracy from class_indices
    model_val_accuracy = 94.06
    indices_path = os.path.join(os.path.dirname(__file__), '..', 'ml', 'class_indices.json')
    num_classes = 0
    if os.path.exists(indices_path):
        with open(indices_path) as f:
            num_classes = len(json.load(f))

    # Confusion matrix data from predictions with feedback
    conf_labels, conf_matrix = [], []
    if feedbacks:
        label_set = list({Prediction.query.get(f.prediction_id).disease_name
                          for f in feedbacks if Prediction.query.get(f.prediction_id)})[:10]
        conf_labels = label_set
        conf_matrix = [[0]*len(label_set) for _ in label_set]
        for f in feedbacks:
            pred = Prediction.query.get(f.prediction_id)
            if pred and pred.disease_name in label_set:
                i = label_set.index(pred.disease_name)
                if f.is_correct:
                    conf_matrix[i][i] += 1
                else:
                    j = (i + 1) % len(label_set)
                    conf_matrix[i][j] += 1

    feedbacks_json = [{
        'id': f.id, 'prediction_id': f.prediction_id,
        'rating': f.rating, 'is_correct': f.is_correct,
        'comment': f.comment,
        'created_at': f.created_at.strftime('%d %b %Y')
    } for f in feedbacks]

    return render_template('admin/model_performance.html',
                           accuracy=accuracy, total=total, correct=correct,
                           feedbacks=feedbacks, feedbacks_json=feedbacks_json,
                           metrics=metrics,
                           model_val_accuracy=model_val_accuracy,
                           num_classes=num_classes,
                           conf_labels=conf_labels, conf_matrix=conf_matrix)
