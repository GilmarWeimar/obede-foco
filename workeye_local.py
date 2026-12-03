from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from threading import Timer
from threading import Lock
import json
import os
import re
import tempfile
import webbrowser


HOST = "127.0.0.1"
PORT = int(os.environ.get("OBEDE_PORT", "4173"))
APP_DIR = Path(__file__).resolve().parent / "dist"
DATA_FILE = Path(__file__).resolve().parent / "data" / "history.json"
DATA_LOCK = Lock()
DATE_PATTERN = re.compile(r"^\d{4}-\d{2}-\d{2}$")


class LocalOnlyHandler(SimpleHTTPRequestHandler):
    def do_GET(self):
        if self.path != "/api/history":
            return super().do_GET()
        with DATA_LOCK:
            try:
                data = json.loads(DATA_FILE.read_text(encoding="utf-8"))
            except (FileNotFoundError, json.JSONDecodeError):
                data = {"version": 1, "days": {}, "deleted": {}}
        self.send_json(200, data)

    def do_POST(self):
        if self.path != "/api/history" or self.headers.get("Content-Type", "").split(";")[0] != "application/json":
            return self.send_json(400, {"error": "Requisição inválida"})
        origin = self.headers.get("Origin")
        if origin and origin != f"http://{HOST}:{PORT}":
            return self.send_json(403, {"error": "Origem não permitida"})
        try:
            size = int(self.headers.get("Content-Length", "0"))
            if size < 1 or size > 1_000_000:
                raise ValueError()
            payload = json.loads(self.rfile.read(size))
            date, day = payload["date"], payload["day"]
            if not isinstance(date, str) or not DATE_PATTERN.fullmatch(date):
                raise ValueError()
            if day is not None and (not isinstance(day, dict) or not isinstance(day.get("periods", []), list)):
                raise ValueError()
        except (ValueError, KeyError, json.JSONDecodeError, TypeError):
            return self.send_json(400, {"error": "Dados inválidos"})
        with DATA_LOCK:
            try:
                data = json.loads(DATA_FILE.read_text(encoding="utf-8"))
            except (FileNotFoundError, json.JSONDecodeError):
                data = {"version": 1, "days": {}, "deleted": {}}
            days = data.setdefault("days", {})
            deleted = data.setdefault("deleted", {})
            if day is None:
                days.pop(date, None)
                deleted[date] = True
            else:
                days[date] = day
                deleted.pop(date, None)
            DATA_FILE.parent.mkdir(parents=True, exist_ok=True)
            handle, temp_path = tempfile.mkstemp(dir=DATA_FILE.parent, prefix="history-", suffix=".tmp")
            try:
                with os.fdopen(handle, "w", encoding="utf-8") as output:
                    json.dump(data, output, ensure_ascii=False, indent=2)
                    output.flush()
                    os.fsync(output.fileno())
                os.replace(temp_path, DATA_FILE)
            finally:
                if os.path.exists(temp_path):
                    os.unlink(temp_path)
        self.send_json(200, {"saved": True})

    def send_json(self, status, data):
        body = json.dumps(data, ensure_ascii=False).encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def end_headers(self):
        self.send_header("Cache-Control", "no-store")
        self.send_header("X-Content-Type-Options", "nosniff")
        self.send_header("Referrer-Policy", "no-referrer")
        self.send_header("Permissions-Policy", "camera=(self), microphone=(), geolocation=()")
        super().end_headers()

    def log_message(self, format, *args):
        pass


def open_app():
    webbrowser.open(f"http://{HOST}:{PORT}/", new=1)


if __name__ == "__main__":
    os.chdir(APP_DIR)
    try:
        server = ThreadingHTTPServer((HOST, PORT), LocalOnlyHandler)
    except OSError:
        print(f"A porta {PORT} já está em uso. Encerre a instância anterior do Obede Foco e tente novamente.")
        raise SystemExit(1)
    Timer(0.5, open_app).start()
    print(f"Obede Foco iniciado em http://{HOST}:{PORT}")
    print("Somente este computador pode acessar. Feche esta janela para encerrar.")
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        pass
    finally:
        server.server_close()
