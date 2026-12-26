import threading
from http.server import HTTPServer
from urllib.request import urlopen

from app import Handler


def test_application_returns_message(monkeypatch):
    monkeypatch.setenv("APP_MESSAGE", "CI Test Successful")

    server = HTTPServer(("127.0.0.1", 0), Handler)
    thread = threading.Thread(target=server.serve_forever)
    thread.start()

    try:
        url = f"http://127.0.0.1:{server.server_port}"
        with urlopen(url) as response:
            assert response.status == 200
            assert b"CI Test Successful" in response.read()
    finally:
        server.shutdown()
        server.server_close()
        thread.join()