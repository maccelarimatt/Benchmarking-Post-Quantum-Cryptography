from __future__ import annotations

"""
Desktop entrypoint that embeds the existing Flask GUI inside a native window.

It spins up the Flask app on a free localhost port, opens it via pywebview,
and shuts the server down when the window closes. Designed to be bundled with
PyInstaller into a standalone executable.
"""

import os
import socket
import sys
import threading
from pathlib import Path
from typing import Optional

import webview
from werkzeug.serving import make_server


def _resolve_base_dir() -> Path:
    """Return the directory that holds templates/static in source or PyInstaller."""
    if hasattr(sys, "_MEIPASS"):
        return Path(sys._MEIPASS)
    return Path(__file__).resolve().parent


BASE_DIR = _resolve_base_dir()


def _set_workdir() -> None:
    """Make relative paths (templates/results) resolve near the bundle."""
    try:
        os.chdir(BASE_DIR)
    except OSError:
        # If we cannot change directories, keep going with the current one.
        pass


def _find_free_port() -> int:
    """Ask the OS for an available TCP port on localhost."""
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as sock:
        sock.bind(("127.0.0.1", 0))
        return int(sock.getsockname()[1])


class _FlaskServerThread(threading.Thread):
    """Run the Flask WSGI server in a background thread."""

    def __init__(self, flask_app, host: str = "127.0.0.1", port: Optional[int] = None) -> None:
        super().__init__(daemon=True)
        self._server = make_server(host, port or 0, flask_app, threaded=True)
        self.port = int(self._server.server_port)
        self._ctx = flask_app.app_context()

    def run(self) -> None:
        self._ctx.push()
        self._server.serve_forever()

    def stop(self) -> None:
        self._server.shutdown()
        self._ctx.pop()


def main() -> None:
    """Start Flask, open the webview window, and tear down cleanly."""
    _set_workdir()
    # Import inside the function so PyInstaller pulls the module and our cwd is set.
    from webapp.app import app as flask_app

    port = _find_free_port()
    server = _FlaskServerThread(flask_app, port=port)
    server.start()

    url = f"http://127.0.0.1:{server.port}"
    webview.create_window("PQC Bench", url, width=1280, height=840)
    try:
        webview.start()
    finally:
        server.stop()


if __name__ == "__main__":
    main()
