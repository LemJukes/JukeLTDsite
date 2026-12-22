"""Static dev server for the preview pane: like `python -m http.server`, but never cached,
so edited ES modules and stylesheets show up on the next reload."""
import functools
import http.server
import sys

port = int(sys.argv[1]) if len(sys.argv) > 1 else 8123


class NoCache(http.server.SimpleHTTPRequestHandler):
    def end_headers(self):
        self.send_header('Cache-Control', 'no-store')
        super().end_headers()


handler = functools.partial(NoCache, directory='.')
http.server.ThreadingHTTPServer(('127.0.0.1', port), handler).serve_forever()
