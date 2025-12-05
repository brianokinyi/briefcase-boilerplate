"""Configuration module for Flask application."""
from app.backend.config.config import Config, DevelopmentConfig, ProductionConfig, config

__all__ = ['Config', 'DevelopmentConfig', 'ProductionConfig', 'config']

