# Backend Structure

This backend follows Flask best practices with a factory pattern, blueprints, and proper separation of concerns.

## Structure

```
backend/
├── app/                    # Flask application package
│   └── __init__.py         # Application factory
├── config/                 # Configuration module
│   ├── __init__.py
│   └── config.py          # Environment-based config classes
├── routes/                 # Route blueprints
│   ├── __init__.py
│   ├── api.py             # API routes blueprint
│   └── spa.py             # SPA serving routes blueprint
├── models/                 # Database models (SQLAlchemy)
│   ├── __init__.py
│   └── example.py         # Example model
├── services/               # Business logic layer
│   ├── __init__.py
│   └── example_service.py # Example service
├── utils/                  # Utility functions
│   ├── __init__.py
│   └── helpers.py         # Helper functions
├── ui/                     # Vue.js build output (generated)
│   └── dist/
├── start.py                # Entry point for Briefcase
└── wsgi.py                 # WSGI entry point for production
```

## Key Features

- **Factory Pattern**: Application created via `create_app()` function
- **Blueprints**: Routes organized in separate blueprint modules
- **Configuration**: Environment-based configuration (development/production)
- **Separation of Concerns**: Routes, services, and models are separated
- **SPA Support**: Built-in support for serving Vue.js SPA

## Adding New Routes

1. Create a new blueprint in `routes/`:

```python
# routes/users.py
from flask import Blueprint

users_bp = Blueprint('users', __name__)

@users_bp.route('/users', methods=['GET'])
def get_users():
    return {'users': []}
```

2. Register it in `routes/__init__.py`:

```python
from app.backend.routes.users import users_bp
```

3. Register in `app/__init__.py`:

```python
from app.backend.routes import users_bp
app.register_blueprint(users_bp, url_prefix='/api')
```

## Adding Services

Create service classes in `services/` to handle business logic:

```python
# services/user_service.py
class UserService:
    @staticmethod
    def get_user_by_id(user_id):
        # Business logic here
        return user
```

## Configuration

Configuration is managed in `config/config.py`. Set environment variables:

- `FLASK_ENV`: Set to 'development' or 'production'
- `SECRET_KEY`: Flask secret key (optional, has default)

## Running

### Development (via Briefcase)
```bash
briefcase dev
```

### Direct Flask
```bash
python app/backend/start.py
```

### Production (WSGI)
```bash
gunicorn app.backend.wsgi:app -w 4 -b 0.0.0.0:8080
```

## Adding Database Support

To add SQLAlchemy:

1. Install Flask-SQLAlchemy:
```bash
pip install flask-sqlalchemy
```

2. Initialize in `app/__init__.py`:
```python
from flask_sqlalchemy import SQLAlchemy
db = SQLAlchemy()
db.init_app(app)
```

3. Create models in `models/` directory

4. Use Flask-Migrate for migrations:
```bash
pip install flask-migrate
flask db init
flask db migrate -m "Initial migration"
flask db upgrade
```

