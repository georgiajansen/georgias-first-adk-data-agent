from fastapi import FastAPI
from fastapi.responses import HTMLResponse
from pydantic import BaseModel

from .agent_data import make_data_agent
from .runner_helpers import run_adk_agent_interaction

# 1) Create the web app
app = FastAPI(title="ADK Data Agent API", version="0.1.0")

# 2) Build a single Agent instance to reuse (simple + fast for demos)
agent = make_data_agent()

# 3) Request/Response models for the /chat endpoint
class ChatIn(BaseModel):
    text: str

class ChatOut(BaseModel):
    reply: str

# 4) Minimal browser UI so you (or anyone) can chat without extra tools
@app.get("/", response_class=HTMLResponse)
def index():
    return """
<!doctype html>
<html>
  <head><meta charset="utf-8"><title>ADK Data Agent</title></head>
  <body style="font-family: system-ui, sans-serif; max-width: 640px; margin: 40px auto;">
    <h1>ADK Data Agent (CSV)</h1>
    <p>Try: <code>load data/sample.csv</code>, <code>columns</code>, <code>summary</code>, <code>mean of price</code></p>
    <form id="f">
      <input id="msg" style="width:80%" placeholder="your message" />
      <button>Send</button>
    </form>
    <pre id="out" style="background:#f7f7f7; padding:12px; white-space:pre-wrap;"></pre>
    <script>
      const f = document.getElementById('f');
      const msg = document.getElementById('msg');
      const out = document.getElementById('out');
      f.onsubmit = async (e) => {
        e.preventDefault();
        const text = msg.value.trim();
        if (!text) return;
        out.textContent += "> " + text + "\\n";
        const r = await fetch("/chat", {
          method:"POST",
          headers:{"Content-Type":"application/json"},
          body:JSON.stringify({text})
        });
        const j = await r.json();
        out.textContent += (j.reply || JSON.stringify(j)) + "\\n\\n";
        msg.value = "";
      };
    </script>
  </body>
</html>
"""

# 5) API endpoint the UI (and Swagger) will call
@app.post("/chat", response_model=ChatOut)
def chat(body: ChatIn):
    reply = run_adk_agent_interaction(agent, body.text)
    return ChatOut(reply=reply)
