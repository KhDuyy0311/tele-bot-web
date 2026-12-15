import os
import requests
from flask import Flask, render_template, request, jsonify

app = Flask(__name__)

BOT_TOKEN = os.environ.get("BOT_TOKEN")
TELEGRAM_API = f"https://api.telegram.org/bot{BOT_TOKEN}"

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/api/send", methods=["POST"])
def send_message():
    data = request.get_json()
    chat_id = data.get("chatId")
    text = data.get("text")
    try:
        res = requests.post(
            f"{TELEGRAM_API}/sendMessage",
            json={"chat_id": chat_id, "text": text},
            timeout=10
        )
        return jsonify({"success": True, "data": res.json()})
    except Exception as e:
        return jsonify({"success": False, "error": str(e)}), 500

@app.route("/api/updates", methods=["GET"])
def get_updates():
    try:
        res = requests.get(f"{TELEGRAM_API}/getUpdates", timeout=10)
        return jsonify(res.json())
    except Exception as e:
        return jsonify({"success": False, "error": str(e)}), 500

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port)
