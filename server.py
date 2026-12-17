from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
import os

os.chdir(Path(__file__).parent)
HOST, PORT = "127.0.0.1", 8000
print(f"SHASHKA PRO: http://{HOST}:{PORT}")
print("Serverni to'xtatish: Ctrl+C")
server = ThreadingHTTPServer((HOST, PORT), SimpleHTTPRequestHandler)
try:
    server.serve_forever()
except KeyboardInterrupt:
    print("\\nServer to'xtatildi.")
finally:
    server.server_close()
