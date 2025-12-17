from http.server import BaseHTTPRequestHandler, HTTPServer

class MiHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        self.send_response(200)
        self.send_header("Content-type", "text/plain")
        self.end_headers()
        self.wfile.write(b"Hola mundo desde http.server!")

        
server = HTTPServer(("localhost", 8000), MiHandler)
print("Servidor corriendo en http://localhost:8000")
server.serve_forever()
