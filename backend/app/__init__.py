from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from flask_login import LoginManager
from flask_migrate import Migrate
from flask_bcrypt import Bcrypt
from flask_mail import Mail
from config import Config

db = SQLAlchemy()
login_manager = LoginManager()
migrate = Migrate()
bcrypt = Bcrypt()
mail = Mail()

login_manager.login_view = 'auth.login'
login_manager.login_message_category = 'info'

def create_app():
    app = Flask(
        __name__,
        template_folder='../../frontend/templates',
        static_folder='../../frontend/static'
    )
    app.config.from_object(Config)

    db.init_app(app)
    login_manager.init_app(app)
    migrate.init_app(app, db)
    bcrypt.init_app(app)
    mail.init_app(app)

    from app.routes.auth import auth
    from app.routes.main import main
    from app.routes.admin import admin
    from app.routes.expert import expert
    from app.routes.prediction import prediction
    from app.routes.profile import profile
    from app.routes.notification import notification

    app.register_blueprint(auth, url_prefix='/auth')
    app.register_blueprint(main, url_prefix='/')
    app.register_blueprint(admin, url_prefix='/admin')
    app.register_blueprint(expert, url_prefix='/expert')
    app.register_blueprint(prediction, url_prefix='/prediction')
    app.register_blueprint(profile, url_prefix='/profile')
    app.register_blueprint(notification, url_prefix='/notification')

    app.jinja_env.globals['enumerate'] = enumerate

    return app
