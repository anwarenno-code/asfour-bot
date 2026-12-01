
import os
import requests
from flask import Flask, request

app = Flask(__name__)

BOT_TOKEN = os.getenv("BOT_TOKEN")
WEBHOOK_SECRET = os.getenv("WEBHOOK_SECRET")

def send_message(chat_id, text):
    url = f"https://api.telegram.org/bot{BOT_TOKEN}/sendMessage"
    requests.post(url, json={
        "chat_id": chat_id,
        "text": text
    }, timeout=15)

@app.route("/")
def home():
    return "AsFoUr Bot is alive!"

@app.route("/webhook", methods=["POST"])
def webhook():
    if not WEBHOOK_SECRET:
        return "Not configured", 503

    if request.headers.get(
        "X-Telegram-Bot-Api-Secret-Token"
    ) != WEBHOOK_SECRET:
        return "Forbidden", 403

    data = request.get_json(silent=True) or {}
    message = data.get("message", {})
    chat = message.get("chat", {})
    chat_id = chat.get("id")
    text = message.get("text", "")

    if not chat_id or not text:
        return "OK"

    if text == "/start":
        send_message(
            chat_id,
            "أهلاً بيك في AsFoUr Bot! 🐦"
        )

    elif text == "/games":
        send_message(
            chat_id,
            "🎮 ألعاب AsFoUr Bot:\n\n🎌 خمن الأنمي"
        )

    return "OK"

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(os.getenv("PORT", 10000)))
