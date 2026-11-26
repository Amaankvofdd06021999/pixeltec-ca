"""Local preview server for dist/.

Like `python3 -m http.server`, but every response carries `Cache-Control: no-cache`, so a browser
always revalidates and never shows a page or stylesheet from before the last build.
"""

import sys
from functools import partial
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path


class Handler(SimpleHTTPRequestHandler):
    def end_headers(self):
        self.send_header('Cache-Control', 'no-cache')
        super().end_headers()

    def log_message(self, fmt, *args):
        pass


def main():
    port = int(sys.argv[1]) if len(sys.argv) > 1 else 8080
    root = Path(__file__).resolve().parents[1] / 'dist'
    server = ThreadingHTTPServer(('', port), partial(Handler, directory=str(root)))
    print(f'Serving {root} at http://localhost:{port}')
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        pass


if __name__ == '__main__':
    main()
