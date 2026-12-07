"""Simple chat UI. Run: python app.py  ->  open http://127.0.0.1:5000"""
from flask import Flask, jsonify, request
from chatbot import FAQChatbot

app = Flask(__name__)
bot = FAQChatbot()

PAGE = """<!doctype html><html><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>LearnHub FAQ Bot</title>
<style>
body{font-family:system-ui,sans-serif;background:#0f172a;margin:0;display:flex;justify-content:center}
#box{width:100%;max-width:480px;height:100vh;display:flex;flex-direction:column;background:#fff}
h1{margin:0;padding:14px;background:#1e3a8a;color:#fff;font-size:18px}
#log{flex:1;overflow-y:auto;padding:12px;background:#f1f5f9}
.m{max-width:80%;padding:8px 12px;margin:6px 0;border-radius:14px;line-height:1.4}
.u{background:#1e3a8a;color:#fff;margin-left:auto}.b{background:#fff;border:1px solid #cbd5e1}
form{display:flex;gap:8px;padding:10px;border-top:1px solid #e2e8f0}
input{flex:1;padding:10px;border:1px solid #cbd5e1;border-radius:20px;font-size:16px}
button{padding:10px 16px;border:0;border-radius:20px;background:#1e3a8a;color:#fff}
</style></head><body><div id="box"><h1>LearnHub FAQ Bot</h1>
<div id="log"><div class="m b">Hi! Ask me anything about accounts, courses, payments or refunds.</div></div>
<form id="f"><input id="q" placeholder="Type your question..." autocomplete="off"><button>Send</button></form></div>
<script>
const log=document.getElementById('log'),q=document.getElementById('q');
function add(t,c){const d=document.createElement('div');d.className='m '+c;d.textContent=t;log.appendChild(d);log.scrollTop=log.scrollHeight;}
document.getElementById('f').onsubmit=async e=>{e.preventDefault();const t=q.value.trim();if(!t)return;
add(t,'u');q.value='';
const r=await fetch('/ask',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({question:t})});
add((await r.json()).answer,'b');};
</script></body></html>"""


@app.route("/")
def home():
    return PAGE


@app.route("/ask", methods=["POST"])
def ask():
    answer, matched, score = bot.get_answer(request.json.get("question", ""))
    return jsonify(answer=answer, matched=matched, score=score)


if __name__ == "__main__":
    app.run(debug=True)
