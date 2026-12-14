"""Serve the static frontend and proxy API requests to FastAPI on port 8000."""
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.error import HTTPError, URLError
from urllib.request import Request, urlopen

API_ORIGIN = "http://127.0.0.1:8000"
FRONTEND_DIR = Path(__file__).resolve().parent


class FrontendHandler(SimpleHTTPRequestHandler):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=str(FRONTEND_DIR), **kwargs)

    def _proxy_api(self):
        body = self.rfile.read(int(self.headers.get("Content-Length", "0")))
        headers = {
            key: value for key, value in self.headers.items()
            if key.lower() not in {"host", "connection", "content-length"}
        }
        request = Request(f"{API_ORIGIN}{self.path}", data=body or None,
                          headers=headers, method=self.command)
        try:
            with urlopen(request, timeout=30) as response:
                payload = response.read()
                self.send_response(response.status)
                for key, value in response.headers.items():
                    if key.lower() not in {"transfer-encoding", "connection", "content-encoding"}:
                        self.send_header(key, value)
                self.send_header("Content-Length", str(len(payload)))
                self.end_headers()
                self.wfile.write(payload)
        except HTTPError as error:
            payload = error.read()
            self.send_response(error.code)
            self.send_header("Content-Type", error.headers.get("Content-Type", "application/json"))
            self.send_header("Content-Length", str(len(payload)))
            self.end_headers()
            self.wfile.write(payload)
        except (URLError, TimeoutError) as error:
            payload = (f'{{"detail":"Backend unavailable: {error}"}}').encode()
            self.send_response(502)
            self.send_header("Content-Type", "application/json")
            self.send_header("Content-Length", str(len(payload)))
            self.end_headers()
            self.wfile.write(payload)

    def do_GET(self):
        if self.path.startswith(("/api/", "/expenses/")):
            return self._proxy_api()
        return super().do_GET()

    def do_POST(self):
        return self._proxy_api()

    def do_PUT(self):
        return self._proxy_api()

    def do_DELETE(self):
        return self._proxy_api()


if __name__ == "__main__":
    address = ("127.0.0.1", 5500)
    print(f"Frontend ready at http://{address[0]}:{address[1]} (proxying API to {API_ORIGIN})")
    ThreadingHTTPServer(address, FrontendHandler).serve_forever()
