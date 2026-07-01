"""
Fixtures for the VoiceRecog test suite.
Serves the static app with Python's built-in HTTP server for the test session.
Override with BASE_URL=... pytest to test a hosted instance (e.g. GitHub Pages).
"""
import os
import sys
import time
import socket
import subprocess
import pathlib

import pytest

ROOT = pathlib.Path(__file__).resolve().parent.parent
PORT = int(os.environ.get("PORT", "8137"))
BASE_URL = os.environ.get("BASE_URL", f"http://127.0.0.1:{PORT}")


def _port_open(host, port):
    with socket.socket() as s:
        s.settimeout(0.5)
        return s.connect_ex((host, port)) == 0


@pytest.fixture(scope="session")
def base_url():
    proc = None
    if not _port_open("127.0.0.1", PORT) and BASE_URL == f"http://127.0.0.1:{PORT}":
        proc = subprocess.Popen([sys.executable, "-m", "http.server", str(PORT)],
                                cwd=str(ROOT), stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        for _ in range(30):
            if _port_open("127.0.0.1", PORT):
                break
            time.sleep(0.3)
        else:
            proc.terminate()
            raise RuntimeError("Static server did not start in time.")
    yield BASE_URL
    if proc:
        proc.terminate()
        proc.wait(timeout=10)
