# Project Structure

This document outlines the clean structure of the Desktop App application.

## Directory Structure

```
briefcase_tutorial/
├── frontend/                    # Vue.js frontend application
│   ├── src/
│   │   ├── api/
│   │   │   └── client.js       # Axios API client configuration
│   │   ├── App.vue             # Main Vue component
│   │   ├── main.js             # Vue app entry point
│   │   └── style.css           # Global styles
│   ├── public/
│   │   ├── assets/
│   │   │   └── ann_haliszt.webp
│   │   └── vite.svg
│   ├── index.html              # HTML template
│   ├── package.json             # Frontend dependencies
│   ├── vite.config.js          # Vite configuration
│   └── README.md               # Frontend documentation
│
├── app/                        # Python application package
│   ├── backend/                # Flask backend application
│   │   ├── app/                # Flask application package
│   │   │   └── __init__.py     # Application factory
│   │   ├── config/             # Configuration module
│   │   │   ├── __init__.py
│   │   │   └── config.py       # Environment-based config
│   │   ├── routes/             # Route blueprints
│   │   │   ├── __init__.py
│   │   │   ├── api.py          # API routes blueprint
│   │   │   └── spa.py          # SPA serving routes
│   │   ├── models/             # Database models (SQLAlchemy)
│   │   │   └── __init__.py
│   │   ├── services/           # Business logic layer
│   │   │   └── __init__.py
│   │   ├── utils/              # Utility functions
│   │   │   └── helpers.py      # Helper functions
│   │   ├── ui/                 # Frontend build output directory
│   │   │   └── dist/           # Vue.js production build (generated)
│   │   ├── start.py            # Entry point for Briefcase
│   │   ├── wsgi.py             # WSGI entry point for production
│   │   └── README.md           # Backend documentation
│   ├── app.py                  # Desktop app entry point (webview)
│   ├── __init__.py
│   └── __main__.py
│
├── build_frontend.sh           # Build script (macOS/Linux)
├── build_frontend.bat          # Build script (Windows)
├── pyproject.toml              # Briefcase configuration & dependencies
└── README.md                    # Main documentation

```

## Architecture

### Frontend (Vue.js)

- **Framework**: Vue 3 with Composition API
- **Build Tool**: Vite
- **HTTP Client**: Axios
- **Location**: `frontend/` directory
- **Build Output**: `app/backend/ui/dist/`

### Backend (Flask)

- **Framework**: Flask with Factory Pattern
- **Architecture**: Blueprints, Services, Models separation
- **Configuration**: Environment-based (development/production)
- **CORS**: Enabled for API requests
- **Static Files**: Serves Vue.js build from `ui/dist/`
- **Entry Points**: 
  - `app/backend/start.py` - Briefcase entry point
  - `app/backend/wsgi.py` - Production WSGI entry point
- **Structure**: Follows Flask best practices (similar to [flask-boilerplate](https://github.com/py-package/flask-boilerplate))

### Desktop App (Briefcase)

- **Framework**: Briefcase + pywebview
- **Entry Point**: `app/app.py`
- **Configuration**: `pyproject.toml`

## Development Workflow

1. **Frontend Development**:

   ```bash
   cd frontend
   npm run dev  # Runs on localhost:5173 with hot-reload
   ```

2. **Backend Development**:

   ```bash
   briefcase dev  # Runs Flask on localhost:8080
   ```

3. **Production Build**:
   ```bash
   ./build_frontend.sh  # or build_frontend.bat on Windows
   briefcase package
   ```

## API Structure

- **Base URL**: `/api`
- **Health Check**: `GET /api/health`
- **Client**: `frontend/src/api/client.js`
