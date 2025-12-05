import webview
import threading
import sys
from app.backend.start import startUp, create_app_wrapper as create_app


def start_flask():
    try:
        # Run the startup sequence
        startUp()
        # Start Flask server
        app = create_app()
        # Disable reloader and use_reloader when running in a thread
        # Signal handlers only work in the main thread
        app.run(host="localhost", port=8080, use_reloader=False, use_debugger=True)
    except Exception as e:
        print(f"Backend startup failed: {str(e)}")
        import traceback
        traceback.print_exc()
        sys.exit(1)


def main():
    flask_thread = threading.Thread(target=start_flask)
    flask_thread.daemon = True
    flask_thread.start()

    webview.settings["ALLOW_DOWNLOADS"] = True
    webview.create_window(
        "Desktop App", url="http://localhost:8080", width=1400, height=850
    )
    webview.start()


if __name__ == "__main__":
    main()
