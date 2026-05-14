# server_api.py
import json
from http.server import BaseHTTPRequestHandler, HTTPServer
from prediction import predict_url  

HOST = "0.0.0.0"   
PORT = 8000

class PredictHandler(BaseHTTPRequestHandler):
    def _set_headers(self, status=200):
        self.send_response(status)
        self.send_header("Content-Type", "application/json")
        self.end_headers()

    def do_GET(self):
        
        self._set_headers()
        self.wfile.write(json.dumps({"status": "server_running"}).encode("utf-8"))

    def do_POST(self):
        
        if self.path != "/predict":
            self._set_headers(404)
            self.wfile.write(json.dumps({"error": "invalid_endpoint"}).encode("utf-8"))
            return

        try:
            content_length = int(self.headers.get("Content-Length", 0))
            body = self.rfile.read(content_length)

            
            try:
                data = json.loads(body) if body else {}
            except Exception:
                data = {}

            url = (data.get("url") or "").strip()

            # if url empty -> return helpful error
            if not url:
                self._set_headers(400)
                self.wfile.write(json.dumps({
                    "error": "missing_url",
                    "details": "POST JSON must include a non-empty 'url' field"
                }).encode("utf-8"))
                return

            
            result = predict_url(url)

            if not isinstance(result, dict):
                result = {"url": url, "prediction": "Unknown", "confidence": 0.0}

            def clean_value(v):
                try:
                    
                    import numpy as _np
                    if isinstance(v, (_np.generic,)):
                        return v.item()
                except Exception:
                    pass
                return v

            cleaned = {}
            for k, v in result.items():
                if isinstance(v, (list, tuple)):
                    cleaned[k] = [clean_value(x) for x in v]
                elif isinstance(v, dict):
                    cleaned[k] = {kk: clean_value(vv) for kk, vv in v.items()}
                else:
                    cleaned[k] = clean_value(v)

            
            print("🔹 URL:", url)
            print("🔹 Response to client:", json.dumps(cleaned, ensure_ascii=False))

            self._set_headers(200)
            self.wfile.write(json.dumps(cleaned).encode("utf-8"))

        except Exception as e:
            
            self._set_headers(500)
            error_payload = {
                "error": "server_error",
                "details": str(e)
            }
            print("❌ Server error:", str(e))
            self.wfile.write(json.dumps(error_payload).encode("utf-8"))

    def log_message(self, format, *args):
        
        return

if __name__ == "__main__":
    print(f"🚀 Server running at http://{HOST}:{PORT}/predict")
    httpd = HTTPServer((HOST, PORT), PredictHandler)
    httpd.serve_forever()
