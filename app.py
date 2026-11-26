"""Lightweight web application for ML-Based Digital Lawyer."""

from http.server import BaseHTTPRequestHandler, HTTPServer
import json

from legal_nlp.classifier import LegalQueryClassifier

CLASSIFIER = LegalQueryClassifier().fit()
EVAL_METRICS = LegalQueryClassifier.evaluate_stratified_split()

HTML_PAGE = """<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>ML-Based Digital Lawyer</title>
  <style>
    body { margin: 0; font-family: Inter, system-ui, sans-serif; background: #0a0a0c; color: #f5f5f7; }
    .wrap { max-width: 860px; margin: 40px auto; padding: 0 20px; }
    .card { background: #141417; border: 1px solid #26262b; border-radius: 16px; padding: 24px; margin-bottom: 20px; }
    h1 { margin: 0 0 8px; font-size: 28px; }
    .muted { color: #9498a0; font-size: 14px; }
    textarea { width: 100%; box-sizing: border-box; background: #0a0a0c; color: #f5f5f7; border: 1px solid #26262b; border-radius: 12px; padding: 12px; font-size: 14px; resize: vertical; }
    button { margin-top: 12px; background: #6e6bff; color: #fff; border: 0; border-radius: 999px; padding: 10px 20px; font-weight: 600; cursor: pointer; }
    .pill { display: inline-block; background: rgba(110,107,255,.15); color: #9c9aff; border: 1px solid rgba(110,107,255,.3); padding: 4px 10px; border-radius: 999px; font-size: 12px; font-weight: 600; }
    ul { padding-left: 18px; color: #d4d4d8; font-size: 14px; line-height: 1.6; }
  </style>
</head>
<body>
  <div class="wrap">
    <div class="card">
      <span class="pill">NLP · TF-IDF + Multinomial Naive Bayes</span>
      <h1>ML-Based Digital Lawyer</h1>
      <p class="muted">Enter a legal query below to classify its legal domain, view relevant Indian statutory context, and see suggested next steps.</p>
      <textarea id="query" rows="4" placeholder="e.g., My landlord is refusing to return my security deposit after vacating the flat."></textarea>
      <button onclick="analyze()">Analyze Legal Query</button>
    </div>
    <div id="output" class="card" style="display:none"></div>
  </div>
  <script>
    async function analyze() {
      const q = document.getElementById('query').value.trim();
      if (!q) return;
      const res = await fetch('/api/analyze', {
        method: 'POST',
        headers: {'Content-Type': 'application/json'},
        body: JSON.stringify({query: q})
      });
      const data = await res.json();
      const box = document.getElementById('output');
      box.style.display = 'block';
      box.innerHTML = `
        <span class="pill">${data.predicted_category} · ${(data.confidence * 100).toFixed(1)}% confidence</span>
        <h2 style="margin:12px 0 6px">${data.relevant_statute}</h2>
        <p class="muted">Extracted tokens: ${data.tokens.join(', ')}</p>
        <ul>${data.recommended_next_steps.map(s => '<li>' + s + '</li>').join('')}</ul>
        <p class="muted" style="margin-top:12px;font-size:12px">${data.disclaimer}</p>
      `;
    }
  </script>
</body>
</html>
"""


class RequestHandler(BaseHTTPRequestHandler):
    def _send_json(self, payload: dict, status: int = 200) -> None:
        raw = json.dumps(payload).encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(raw)))
        self.end_headers()
        self.wfile.write(raw)

    def do_GET(self) -> None:
        if self.path == "/api/metrics":
            self._send_json(EVAL_METRICS)
            return
        body = HTML_PAGE.encode("utf-8")
        self.send_response(200)
        self.send_header("Content-Type", "text/html; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def do_POST(self) -> None:
        if self.path != "/api/analyze":
            self._send_json({"error": "Not found"}, 404)
            return
        length = int(self.headers.get("Content-Length", "0"))
        raw = self.rfile.read(length)
        try:
            body = json.loads(raw.decode("utf-8"))
            result = CLASSIFIER.analyze(body.get("query", ""))
            self._send_json(result)
        except ValueError as exc:
            self._send_json({"error": str(exc)}, 400)


if __name__ == "__main__":
    server = HTTPServer(("127.0.0.1", 8080), RequestHandler)
    print("ML-Based Digital Lawyer running at http://127.0.0.1:8080")
    server.serve_forever()
