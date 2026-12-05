from flask import Flask
from app.config import Config
from app.extensions import db, login_manager

def create_app(config_class=Config):
    app = Flask(__name__)
    app.config.from_object(config_class)

    # Initialize extensions
    db.init_app(app)
    login_manager.init_app(app)

    # Import models so SQLAlchemy discovers all relationships
    from app import models

    # Register Blueprints
    from app.routes.auth import auth_bp
    from app.routes.dashboard import dashboard_bp
    from app.routes.diagnostics import diag_bp
    from app.routes.assistant import assistant_bp

    app.register_blueprint(auth_bp)
    app.register_blueprint(dashboard_bp)
    app.register_blueprint(diag_bp)
    app.register_blueprint(assistant_bp)

    return app
from flask import Flask
from app.config import Config
from app.extensions import db, login_manager

def create_app(config_class=Config):
    app = Flask(__name__)
    app.config.from_object(config_class)

    db.init_app(app)
    login_manager.init_app(app)

    # Register models
    from app import models

    # Register blueprints
    from app.routes.auth import auth_bp
    from app.routes.dashboard import dashboard_bp
    from app.routes.automation import auto_bp
    from app.routes.security_audit import sec_bp
    from app.routes.tutorials import tut_bp
    from app.routes.reports import rep_bp
    from app.routes.chat import chat_bp

    app.register_blueprint(auth_bp)
    app.register_blueprint(dashboard_bp)
    app.register_blueprint(auto_bp)
    app.register_blueprint(sec_bp)
    app.register_blueprint(tut_bp)
    app.register_blueprint(rep_bp)
    app.register_blueprint(chat_bp)

    return app

