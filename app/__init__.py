"""
Flask Application Factory
"""
import os
from flask import Flask


def create_app():
    """Create and configure the Flask application."""
    app = Flask(__name__)
    app.secret_key = os.environ.get('SECRET_KEY', 'kriptografi-klasik-secret-key-2026')

    # Register routes
    from app.routes import main_bp
    app.register_blueprint(main_bp)

    return app
