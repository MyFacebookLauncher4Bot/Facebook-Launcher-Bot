import os
from telegram import InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import Application, CommandHandler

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
