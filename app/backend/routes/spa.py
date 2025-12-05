"""SPA (Single Page Application) routes blueprint."""
import os
from flask import Blueprint, send_file, send_from_directory
from pathlib import Path

spa_bp = Blueprint('spa', __name__)

# Cache the UI dist path to avoid recalculating
_ui_dist_path = None


def get_ui_dist_path():
    """Get the UI dist directory path."""
    global _ui_dist_path
    
    if _ui_dist_path is not None:
        return _ui_dist_path
    
    # Try multiple methods to find the UI dist directory
    # Method 1: Relative to this file
    backend_dir = Path(__file__).parent.parent.parent
    ui_dist = backend_dir / "ui" / "dist"
    
    if ui_dist.exists():
        _ui_dist_path = ui_dist
        return _ui_dist_path
    
    # Method 2: Try from app.backend location
    try:
        import app.backend
        backend_module_path = Path(app.backend.__file__).parent
        ui_dist = backend_module_path / "ui" / "dist"
        if ui_dist.exists():
            _ui_dist_path = ui_dist
            return _ui_dist_path
    except:
        pass
    
    # Method 3: Try absolute path from current working directory
    cwd = Path.cwd()
    possible_paths = [
        cwd / "app" / "backend" / "ui" / "dist",
        cwd / "backend" / "ui" / "dist",
    ]
    
    for path in possible_paths:
        if path.exists():
            _ui_dist_path = path
            return _ui_dist_path
    
    # Fallback
    _ui_dist_path = ui_dist
    return _ui_dist_path


@spa_bp.route('/')
def index():
    """Serve Vue.js index.html for root route."""
    dist_dir = get_ui_dist_path()
    index_path = dist_dir / "index.html"
    
    if not index_path.exists():
        return f"Vue.js build not found at {index_path}. Please run 'npm run build' in the frontend directory.", 404
    
    try:
        return send_file(str(index_path), mimetype='text/html')
    except Exception as e:
        return f"Error serving index.html: {str(e)}", 500


@spa_bp.route('/assets/<path:filename>')
def assets(filename):
    """Serve static assets from Vue.js build."""
    dist_dir = get_ui_dist_path()
    assets_dir = dist_dir / "assets"
    
    if not assets_dir.exists():
        return f"Assets directory not found at {assets_dir}.", 404
    
    try:
        return send_from_directory(str(assets_dir), filename)
    except Exception as e:
        return f"Error serving asset {filename}: {str(e)}", 500


@spa_bp.route('/vite.svg')
def vite_svg():
    """Serve vite.svg favicon."""
    dist_dir = get_ui_dist_path()
    vite_svg_path = dist_dir / "vite.svg"
    
    if vite_svg_path.exists():
        return send_file(str(vite_svg_path))
    
    return "File not found.", 404


@spa_bp.route('/<path:path>')
def serve_spa(path):
    """
    Catch-all route for Vue.js SPA routing.
    Serves index.html for all non-API routes.
    """
    # Don't interfere with API routes
    if path.startswith('api/'):
        return {"error": "Not found"}, 404
    
    # Don't interfere with assets (should be handled by /assets/ route)
    if path.startswith('assets/'):
        # This shouldn't happen if routes are registered correctly, but just in case
        dist_dir = get_ui_dist_path()
        assets_dir = dist_dir / "assets"
        filename = path.replace('assets/', '', 1)
        if assets_dir.exists():
            try:
                return send_from_directory(str(assets_dir), filename)
            except:
                pass
    
    # Serve index.html for all other routes (Vue Router will handle it)
    dist_dir = get_ui_dist_path()
    index_path = dist_dir / "index.html"
    
    if index_path.exists():
        return send_file(str(index_path), mimetype='text/html')
    
    return "Vue.js build not found. Please run 'npm run build' in the frontend directory.", 404

