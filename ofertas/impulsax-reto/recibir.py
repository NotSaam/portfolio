"""Servidor local mínimo (solo 127.0.0.1) que guarda en data/pliegos/<ruta> lo que el navegador le envía por POST.
Sirve para bajar PDFs de portales que solo dejan descargar desde el navegador."""
import os
from http.server import BaseHTTPRequestHandler, HTTPServer

BASE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "data", "pliegos")

class H(BaseHTTPRequestHandler):
    def do_POST(self):
        rel = self.path.lstrip("/").replace("..", "")
        dest = os.path.join(BASE, rel)
        os.makedirs(os.path.dirname(dest), exist_ok=True)
        data = self.rfile.read(int(self.headers["Content-Length"]))
        open(dest, "wb").write(data)
        print("guardado", dest, len(data), flush=True)
        self.send_response(200); self.send_header("Access-Control-Allow-Origin", "*"); self.end_headers(); self.wfile.write(b"ok")

HTTPServer(("127.0.0.1", 8765), H).serve_forever()
