import os
from http.server import BaseHTTPRequestHandler, HTTPServer
from threading import Thread
from telegram import InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import Application, CommandHandler

class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        self.send_response(200)
        self.end_headers()
        self.wfile.write(b"Bot is running!")

def run_server():
    port = int(os.environ.get("PORT", 10000))
    server = HTTPServer(("0.0.0.0", port), Handler)
    server.serve_forever()

Thread(target=run_server, daemon=True).start()

async def start(update, context):
    keyboard = [[InlineKeyboardButton(
        "Open Facebook",
        url="https://www.facebook.com"
    )]]
    await update.message.reply_text(
        "Welcome! Click below to open Facebook.",
        reply_markup=InlineKeyboardMarkup(keyboard)
    )

app = Application.builder().token(os.environ["BOT_TOKEN"]).build()
app.add_handler(CommandHandler("start", start))
app.run_polling()
