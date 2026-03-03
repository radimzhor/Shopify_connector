"""
Main routes for the Mergado Flask application.

Contains the primary web routes including index, dashboard, and protected routes.
"""
from flask import Blueprint, render_template, redirect, url_for, request

main_bp = Blueprint('routes', __name__)


@main_bp.route('/')
def index():
    """Home page with login/logout options."""
    # Check if user has token (will be checked via JavaScript)
    return render_template(
        'index.html',
        settings={'flask_env': 'production'}  # Basic settings for template
    )


@main_bp.route('/dashboard')
def dashboard():
    """Dashboard page - authentication handled via JavaScript."""
    return render_template('dashboard.html')


@main_bp.route('/profile')
def profile():
    """User profile page - authentication handled via JavaScript."""
    return render_template('profile.html')


@main_bp.route('/health')
def health():
    """Health check endpoint for monitoring."""
    return {'status': 'healthy', 'service': 'mergado-app'}


@main_bp.route('/debug')
def debug():
    """Debug endpoint showing application configuration (development only)."""
    from settings import settings

    if not settings.flask_debug:
        return {'error': 'Debug endpoint only available in development'}, 403

    return {
        'settings': {
            'flask_env': settings.flask_env,
            'log_level': settings.log_level,
            'host': settings.host,
            'port': settings.port,
        },
        'config': dict(request.headers),
    }
