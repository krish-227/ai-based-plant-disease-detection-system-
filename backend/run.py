from app import create_app, db
from app.models.models import User, Plant, Disease, Prediction, Consultation, Feedback, Notification

app = create_app()

@app.shell_context_processor
def make_shell_context():
    return {
        'db': db,
        'User': User,
        'Plant': Plant,
        'Disease': Disease,
        'Prediction': Prediction,
        'Consultation': Consultation,
        'Feedback': Feedback,
        'Notification': Notification
    }

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)
