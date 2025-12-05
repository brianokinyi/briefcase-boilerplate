"""Flask application factory."""
import os
from flask import Flask
from flask_cors import CORS

from app.backend.config import config


def create_app(config_name=None):
    """
    Create and configure Flask application.
    
    Args:
        config_name: Configuration name ('development', 'production', etc.)
                    Defaults to 'development' if not set.
    
    Returns:
        Flask application instance
    """
    # Load configuration first to get paths
    config_name = config_name or os.environ.get('FLASK_ENV', 'development')
    app_config = config[config_name]
    
    # Create Flask app
    # Don't set static_folder here - we'll handle static files via routes
    app = Flask(__name__)
    
    # Load configuration into app
    app.config.from_object(app_config)
    
    # Store UI dist path in config for routes to use
    app.config['UI_DIST_DIR'] = app_config.UI_DIST_DIR
    
    # Initialize extensions
    if app.config.get('CORS_ENABLED', True):
        CORS(app)
    
    # Register blueprints
    # Register API blueprint first (has URL prefix, won't conflict)
    from app.backend.routes import api_bp, spa_bp
    app.register_blueprint(api_bp, url_prefix=app.config['API_PREFIX'])
    
    # Register SPA blueprint last (catch-all routes)
    # Flask's static file handler will serve files before blueprint routes
    app.register_blueprint(spa_bp)
    
    # Initialize app with config
    app_config.init_app(app)
    
    # Debug: Print configuration
    if app.config.get('DEBUG'):
        ui_dist = app.config.get('UI_DIST_DIR')
        print(f"✓ Flask app initialized")
        print(f"  UI dist dir: {ui_dist}")
        print(f"  UI dist exists: {ui_dist.exists() if ui_dist else 'N/A'}")
        print(f"  Registered blueprints: {list(app.blueprints.keys())}")
    
    return app

