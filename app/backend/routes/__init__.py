"""Routes package - contains all Flask blueprints."""
from app.backend.routes.api import api_bp
from app.backend.routes.spa import spa_bp

__all__ = ['api_bp', 'spa_bp']

