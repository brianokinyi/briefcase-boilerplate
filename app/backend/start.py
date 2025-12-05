"""
Backend entry point for Briefcase desktop app.
This file maintains compatibility with the existing entry point.
"""
from app.backend.app import create_app


def startUp():
    """Initialize backend services."""
    print("Starting backend initialization...")
    try:
        from pathlib import Path
        backend_dir = Path(__file__).parent
        ui_dist = backend_dir / "ui" / "dist"
        print(f"Backend directory: {backend_dir}")
        print(f"UI dist directory: {ui_dist}")
        print(f"UI dist exists: {ui_dist.exists()}")
        if ui_dist.exists():
            index_file = ui_dist / "index.html"
            print(f"Index.html exists: {index_file.exists()}")
    except Exception as e:
        print(f"Warning: Could not verify paths: {e}")


def create_app_wrapper():
    """
    Create Flask application instance.
    Wrapper function for compatibility with existing code.
    """
    return create_app(config_name='development')


# For direct execution
if __name__ == "__main__":
    startUp()
    app = create_app_wrapper()
    app.run(host="localhost", port=8080)
