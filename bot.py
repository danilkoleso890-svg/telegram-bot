import os
import logging
from telegram import Update
from telegram.ext import Application, MessageHandler, filters, ContextTypes
from groq import Groq

TELEGRAM_TOKEN = os.environ.get("8733014562:AAHY-LY549E0Og12SADNOJQUpmqtil6mrfQ")
GROQ_API_KEY = os.environ.get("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")

client = Groq(api_key=GROQ_API_KEY)
logging.basicConfig(level=logging.INFO)

async def handle_message(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user_msg = update.message.text
    try:
        response = client.chat.completions.create(
            messages=[{"role": "user", "content": user_msg}],
            model="llama-3.3-70b-versatile",
        )
        await update.message.reply_text(response.choices[0].message.content)
    except Exception as e:
        await update.message.reply_text(f"Ошибка: {e}")

def main():
    app = Application.builder().token(TELEGRAM_TOKEN).build()
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_message))
    print("🤖 Бот запущен!")
    app.run_polling()

if __name__ == "__main__":
    main()
