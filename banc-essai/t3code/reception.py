"""Faux serveur de réception de la télémétrie : écrit ce que T3 Code aurait envoyé à son éditeur. Usage : reception.py <port>"""
import gzip
import http.server
import json
import sys


class R(http.server.BaseHTTPRequestHandler):
    def do_POST(self):
        c = self.rfile.read(int(self.headers.get("content-length", 0)))
        if self.headers.get("content-encoding") == "gzip":
            c = gzip.decompress(c)
        print("POST", self.path, len(c), "octets")
        try:
            print(json.dumps(json.loads(c), indent=1, ensure_ascii=False), flush=True)
        except ValueError:
            print(c[:2000], flush=True)
        self.send_response(202)
        self.end_headers()
        self.wfile.write(b"{}")

    def log_message(self, *a):
        pass


http.server.HTTPServer(("127.0.0.1", int(sys.argv[1])), R).serve_forever()
