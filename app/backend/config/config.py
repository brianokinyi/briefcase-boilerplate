"""Application configuration classes."""
import os
from pathlib import Path


class Config:
    """Base configuration class."""
    
    # Flask settings
    SECRET_KEY = os.environ.get('SECRET_KEY') or b'_5#y2L"F4Q8z\n\xec]/'
    
    # CORS settings
    CORS_ENABLED = True
    
    # Application settings
    BASE_DIR = Path(__file__).parent.parent.parent.parent
    BACKEND_DIR = Path(__file__).parent.parent
    
    # Vue.js build directory (relative to backend)
    UI_DIST_DIR = BACKEND_DIR / "ui" / "dist"
    UI_ASSETS_DIR = UI_DIST_DIR / "assets"
    
    # API settings
    API_PREFIX = "/api"
    
    @staticmethod
    def init_app(app):
        """Initialize application with configuration."""
        pass


class DevelopmentConfig(Config):
    """Development configuration."""
    DEBUG = True
    TESTING = False


class ProductionConfig(Config):
    """Production configuration."""
    DEBUG = False
    TESTING = False


# Configuration mapping
config = {
    'development': DevelopmentConfig,
    'production': ProductionConfig,
    'default': DevelopmentConfig
}

