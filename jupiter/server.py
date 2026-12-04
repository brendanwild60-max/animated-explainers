"""Tiny local server for the pirate animation.

Serves this folder at http://127.0.0.1:8765 and accepts the frames and audio
that the page's exportVideo() posts, saving them into ./export so ffmpeg can
turn them into an MP4.
"""
import base64
import http.server
import os
import re

ROOT = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(ROOT, "export")


class Handler(http.server.SimpleHTTPRequestHandler):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=ROOT, **kwargs)

    def do_POST(self):
        length = int(self.headers.get("Content-Length", 0))
        data = self.rfile.read(length)
        m = re.fullmatch(r"/frame/(\d{1,5})", self.path)
        if m:
            name = f"frame_{int(m.group(1)):05d}.jpg"
        elif self.path == "/audio":
            name = "audio.wav"
        else:
            self.send_error(404)
            return
        if data.startswith(b"data:"):
            data = base64.b64decode(data.split(b",", 1)[1])
        os.makedirs(OUT, exist_ok=True)
        with open(os.path.join(OUT, name), "wb") as f:
            f.write(data)
        self.send_response(204)
        self.end_headers()

    def log_message(self, *args):
        pass


if __name__ == "__main__":
    port = int(os.environ.get("PORT", 8765))
    print(f"Serving on http://127.0.0.1:{port}", flush=True)
    http.server.ThreadingHTTPServer(("127.0.0.1", port), Handler).serve_forever()
