import os
from http.server import BaseHTTPRequestHandler, HTTPServer
from html import escape

class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        message = escape(os.getenv("APP_MESSAGE", "Hello from Docker!"))
        body = f"<h1>{message}</h1>".encode("utf-8")
        self.send_response(200)
        self.send_header("Content-Type", "text/html; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

if __name__ == "__main__":
    port = int(os.getenv("PORT", "8080"))
    print(f"App running on port {port}", flush=True)
    HTTPServer(("0.0.0.0", port), Handler).serve_forever()
