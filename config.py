"""
Base configuration loader for the Mergado Flask application.
Handles Flask app creation, logging setup, and blueprint registration.
"""
import logging
import sys
from typing import Dict, Any
import os

from flask import Flask

from app.auth.oauth import auth_bp
from app.middleware.error_handlers import register_error_handlers
from app.middleware.logging import setup_logging
from settings import settings


def create_app(config_object: str = None) -> Flask:
    template_dir = os.path.join(os.path.dirname(__file__), 'app', 'templates')
    app = Flask(__name__, template_folder=template_dir)
    """
    Create and configure the Flask application.

    Args:
        config_object: Optional configuration object name

    Returns:
        Configured Flask application instance
    """
    app = Flask(__name__)

    # Load configuration
    _load_config(app, config_object)

    # Setup logging
    setup_logging(app)

    # Register blueprints
    _register_blueprints(app)

    # Register error handlers
    register_error_handlers(app)

    # Initialize database (placeholder for future implementation)
    # _init_database(app)

    return app


def _load_config(app: Flask, config_object: str = None) -> None:
    """Load Flask configuration from settings and optional config object."""
    # Basic Flask configuration from settings
    app.config.update(
        SECRET_KEY=settings.flask_secret_key,
        DEBUG=settings.flask_debug,
        TESTING=getattr(settings, 'testing', False),
    )

    # Database configuration
    app.config['SQLALCHEMY_DATABASE_URI'] = settings.database_url
    app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

    # Session configuration
    app.config['SESSION_TYPE'] = 'filesystem'
    app.config['SESSION_PERMANENT'] = False

    # Load additional config if provided
    if config_object:
        app.config.from_object(config_object)


def _register_blueprints(app: Flask) -> None:
    """Register all application blueprints."""
    app.register_blueprint(auth_bp, url_prefix='/auth')

    # Import and register other blueprints here as they are created
    from app.routes.main import main_bp
    app.register_blueprint(main_bp)
    # from app.routes import main_bp
    # app.register_blueprint(main_bp)


def _init_database(app: Flask) -> None:
    """Initialize database connection and create tables."""
    # Placeholder for future database initialization
    # This will be implemented when we add database models
    pass

    # Initialize request logging middleware
    from app.middleware.logging import init_request_logging
    init_request_logging(app)
