import os
import requests
from datetime import datetime
from telegram import Update
from telegram.ext import ApplicationBuilder, CommandHandler, ContextTypes

TOKEN = os.getenv("BOT_TOKEN")

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("Привет! Я бот для мониторинга рынка. Каждый день в 9:00 я дам тебе 3 идеи для инвестиций.")

async def ideas(update: Update, context: ContextTypes.DEFAULT_TYPE):
    # Здесь должен быть реальный код для получения данных с API рынка
    # Сейчас это заглушка
    recs = [
        "Купить акции AAPL (Apple)",
        "Инвестировать в золото",
        "Рассмотреть покупку облигаций США"
    ]
    message = "\n".join(recs)
    await update.message.reply_text(f"Сегодняшние рекомендации:\n{message}")

app = ApplicationBuilder().token(TOKEN).build()
app.add_handler(CommandHandler("start", start))
app.add_handler(CommandHandler("ideas", ideas))

if __name__ == "__main__":
    app.run_polling()
