"""Servidor local do ARA 204 — só 127.0.0.1, só biblioteca padrão."""
from __future__ import annotations

import json
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

from .core import ENTRADA_DEMO, planejar
from .web import PAGINA

PORTA = 2040


class Manipulador(BaseHTTPRequestHandler):
    def _json(self, status: int, valor) -> None:
        corpo = json.dumps(valor, ensure_ascii=False).encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(corpo)))
        self.end_headers()
        self.wfile.write(corpo)

    def do_GET(self) -> None:  # noqa: N802 (API do http.server)
        if self.path == "/":
            corpo = PAGINA.encode("utf-8")
            self.send_response(200)
            self.send_header("Content-Type", "text/html; charset=utf-8")
            self.send_header("Content-Length", str(len(corpo)))
            self.end_headers()
            self.wfile.write(corpo)
        elif self.path == "/api/health":
            self._json(200, {"ok": True, "agente": "ara204", "porta": PORTA})
        elif self.path == "/api/demo":
            self._json(200, planejar(ENTRADA_DEMO))
        else:
            self._json(404, {"erro": "rota não encontrada"})

    def do_POST(self) -> None:  # noqa: N802
        if self.path != "/api/planejar":
            self._json(404, {"erro": "rota não encontrada"})
            return
        try:
            tamanho = min(int(self.headers.get("Content-Length", 0)), 65536)
            entrada = json.loads(self.rfile.read(tamanho) or b"{}")
            if not isinstance(entrada, dict):
                raise ValueError
        except (ValueError, json.JSONDecodeError):
            self._json(400, {"erro": "JSON inválido"})
            return
        self._json(200, planejar(entrada))

    def log_message(self, *_args) -> None:  # silêncio no terminal
        pass


def criar_servidor(porta: int = PORTA) -> ThreadingHTTPServer:
    return ThreadingHTTPServer(("127.0.0.1", porta), Manipulador)


def servir(porta: int = PORTA) -> None:
    servidor = criar_servidor(porta)
    print(f"ARA 204 · Conversas Difíceis em http://127.0.0.1:{porta} (Ctrl+C para parar)")
    try:
        servidor.serve_forever()
    except KeyboardInterrupt:
        pass
