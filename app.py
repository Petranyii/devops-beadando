from decimal import Decimal, InvalidOperation, ROUND_HALF_UP
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from urllib.parse import parse_qs, urlsplit
import json
from pathlib import Path


def calculate(price, discount):
    try:
        price, discount = Decimal(price), Decimal(discount)
        if not price.is_finite() or not discount.is_finite() or not 0 <= price <= 1000000000 or not 0 <= discount <= 100:
            raise ValueError('Érvénytelen ár vagy kedvezmény.')
        saving = (price * discount / 100).quantize(Decimal('0.01'), rounding=ROUND_HALF_UP)
        return {'total': str((price-saving).quantize(Decimal('0.01'), rounding=ROUND_HALF_UP)), 'saving': str(saving)}
    except (InvalidOperation, TypeError):
        raise ValueError('Érvénytelen szám.') from None


class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        url = urlsplit(self.path)
        if url.path == '/':
            self.respond(200, Path(__file__).with_name('index.html').read_bytes(), 'text/html; charset=utf-8')
        elif url.path == '/calculate':
            args = parse_qs(url.query)
            try:
                result = calculate(args.get('price', [''])[0], args.get('discount', [''])[0])
                self.respond(200, json.dumps(result).encode())
            except ValueError as exc:
                self.respond(400, json.dumps({'error': str(exc)}).encode())
        else:
            self.respond(404, b'{}')

    def respond(self, status, body, content_type='application/json'):
        self.send_response(status)
        self.send_header('Content-Type', content_type)
        self.send_header('Content-Length', str(len(body)))
        self.end_headers()
        self.wfile.write(body)


if __name__ == '__main__':
    ThreadingHTTPServer(('0.0.0.0', 8000), Handler).serve_forever()
