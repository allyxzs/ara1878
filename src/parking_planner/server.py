"""Local JSON API + page, 127.0.0.1 only."""
import json
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from .core import analyze, demo_result, AGENT, PORT
from .web import PAGE
class Handler(BaseHTTPRequestHandler):
    def _send(self,code,body,ctype="application/json"):
        data=body.encode() if isinstance(body,str) else body
        self.send_response(code); self.send_header("Content-Type",ctype)
        self.send_header("Content-Length",str(len(data))); self.end_headers(); self.wfile.write(data)
    def do_GET(self):
        if self.path=="/": self._send(200,PAGE,"text/html; charset=utf-8")
        elif self.path=="/api/health": self._send(200,json.dumps({"ok":True,"agente":AGENT,"porta":PORT},separators=(",",":")))
        elif self.path=="/api/demo": self._send(200,json.dumps(demo_result(),ensure_ascii=False))
        else: self._send(404,json.dumps({"error":"not found"}))
    def do_POST(self):
        if self.path!="/api/plan": return self._send(404,json.dumps({"error":"not found"}))
        try:
            payload=json.loads(self.rfile.read(int(self.headers.get("Content-Length",0))) or b"{}")
            self._send(200,json.dumps(analyze(payload),ensure_ascii=False))
        except Exception as e: self._send(400,json.dumps({"error":str(e)}))
    def log_message(self,*args): pass
def serve():
    print(f"ARA 1878 at http://127.0.0.1:{PORT}",flush=True)
    ThreadingHTTPServer(("127.0.0.1",PORT),Handler).serve_forever()
