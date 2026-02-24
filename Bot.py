from telegram import Update
from telegram.ext import ApplicationBuilder, CommandHandler, ContextTypes
from flask import Flask, request
import os

TOKEN = os.getenv("8426369242:AAHGWa0n_hTt7rrCTPBPeM17VItzP9627V4")

app = Flask(__name__)
telegram_app = ApplicationBuilder().token(TOKEN).build()

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("Jarvis 24/7 ishlayapti 🚀")

telegram_app.add_handler(CommandHandler("start", start))

@app.route(f"/{TOKEN}", methods=["POST"])
def webhook():
    update = Update.de_json(request.get_json(force=True), telegram_app.bot)
    telegram_app.update_queue.put_nowait(update)
    return "ok"

@app.route("/")
def home():
    return "Bot ishlayapti"

if __name__ == "__main__":
    telegram_app.bot.set_webhook(f"https://YOUR-RENDER-LINK.onrender.com/{TOKEN}")
    app.run(host="0.0.0.0", port=10000)
