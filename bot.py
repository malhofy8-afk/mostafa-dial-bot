
import os
import logging
from telegram import Update
from telegram.ext import (
    Application,
    CommandHandler,
    MessageHandler,
    filters,
    ContextTypes,
)

logging.basicConfig(level=logging.INFO)

TOKEN = os.getenv("TELEGRAM_BOT_TOKEN")

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "أهلاً يا مصطفى 👋\n"
        "بوت حجز الخطوط شغال بنجاح!\n"
        "اكتب /help لعرض الأوامر."
    )

async def help_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "أوامر البوت:\n"
        "/start - تشغيل البوت\n"
        "/help - المساعدة\n"
        "إحنا جاهزين لإضافة نظام حجز الخطوط."
    )

async def echo(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "وصلت رسالتك بنجاح ✅\n"
        "البوت متصل بتليجرام."
    )

def main():
    if not TOKEN:
        raise RuntimeError("Telegram token is missing!")

    app = Application.builder().token(TOKEN).build()

    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("help", help_command))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, echo))

    print("Bot is starting...")
    app.run_polling()

if __name__ == "__main__":
    main()

