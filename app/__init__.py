import os
import logging

from dotenv import load_dotenv

from flask import Flask
from flask_migrate import Migrate
from flask_login import LoginManager
from flask_wtf.csrf import CSRFProtect

from database import db
from app.logging import log


login_manager = LoginManager()
csrf = CSRFProtect()
migration = Migrate()


def create_app(environment: str="development"):
    from config import get_config
    from app.views import auth_blueprint, user_blueprint, components_blueprint
    from models import User, AnonymousUser

    # Initialize app
    app = Flask(__name__)
    load_dotenv()

    # Set up environment
    env = environment or os.environ.get("APP_ENV", "development")

    config = get_config(env)
    app.config.from_object(config)
    app.config["APP_ENV"] = env
    log(log.INFO, "Configuration: [%s]", app.config["APP_ENV"])

    if app.config["TESTING"]:
        app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///:memory:"
    else:
        app.config["SQLALCHEMY_DATABASE_URI"] = os.environ.get("SQLALCHEMY_DATABASE_URI")

    log(log.INFO, "SQLALCHEMY_DATABASE_URI: %s", app.config["SQLALCHEMY_DATABASE_URI"])

    # Set up db
    db.init_app(app)
    migration.init_app(app, db)

    # Set up extensions
    login_manager.init_app(app)
    csrf.init_app(app)

    # Register blueprints
    app.register_blueprint(auth_blueprint, url_prefix="/auth")
    app.register_blueprint(user_blueprint, url_prefix="/user")
    app.register_blueprint(components_blueprint)

    # Set up flask login
    @login_manager.user_loader
    def load_user(user_id: str):
        return db.session.get(User, int(user_id))

    login_manager.login_view = "auth.login"
    login_manager.login_message_category = "info"
    login_manager.anonymous_user = AnonymousUser

    # Set up error handlers(as soon as implemented)

    return app
