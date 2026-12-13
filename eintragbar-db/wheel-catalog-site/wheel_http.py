"""Local wheel-only HTTP primitives; no project, cloud or category endpoints."""
from http.server import BaseHTTPRequestHandler

from pathlib import Path
import json
BASE=Path(__file__).resolve().parent
class Handler(BaseHTTPRequestHandler):
    server_version='EintragberWheelPreview/1.0'
    def log_message(self,*args):pass
    def send(self,data,content_type='application/json; charset=utf-8',status=200):
        if not isinstance(data,bytes):data=json.dumps(data,ensure_ascii=False).encode()
        self.send_response(status)
        self.send_header('Content-Type',content_type)
        self.send_header('Content-Length',str(len(data)))
        self.send_header('X-Content-Type-Options','nosniff')
        self.send_header('Cache-Control','no-store')
        self.send_header('Referrer-Policy','no-referrer')
        self.send_header('Content-Security-Policy',"default-src 'self'; style-src 'self' 'unsafe-inline'; img-src 'self' data:; object-src 'none'; frame-ancestors 'none'; form-action 'self'")
        self.end_headers();self.wfile.write(data)
    def do_GET(self):
        if self.path.split('?',1)[0]=='/style.css':
            return self.send((BASE/'style.css').read_bytes(),'text/css; charset=utf-8')
        return self.send({'error':'Not found'},status=404)
