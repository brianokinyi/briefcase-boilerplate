"""
WSGI entry point for production deployment.
Can be used with gunicorn or other WSGI servers.
"""
from app.backend.app import create_app

# Create application instance
app = create_app(config_name='production')

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8080)

