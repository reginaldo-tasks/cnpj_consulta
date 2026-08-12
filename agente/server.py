import json
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

from acbr_consulta_cnpj import ACBrConsultaCNPJClient


client = ACBrConsultaCNPJClient()


class AgentHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        if self.path == "/health":
            self._json({"ok": True, "servico": "agente-acbr", "acbr_disponivel": client.disponivel()})
            return
        self._json({"ok": False, "erro": "Rota nao encontrada."}, status=404)

    def do_POST(self):
        if self.path != "/consulta-cnpj":
            self._json({"ok": False, "erro": "Rota nao encontrada."}, status=404)
            return

        length = int(self.headers.get("Content-Length", "0"))
        body = self.rfile.read(length).decode("utf-8")
        payload = json.loads(body or "{}")
        resposta = client.consultar(payload.get("cnpj", ""))
        self._json(resposta, status=200 if resposta.get("ok") else 422)

    def log_message(self, format, *args):
        return

    def _json(self, payload, status=200):
        data = json.dumps(payload, ensure_ascii=False).encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(data)))
        self.end_headers()
        self.wfile.write(data)


if __name__ == "__main__":
    server = ThreadingHTTPServer(("127.0.0.1", 8765), AgentHandler)
    print("Agente ACBr em http://127.0.0.1:8765")
    server.serve_forever()
