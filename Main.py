import os
from telegram import Update
from telegram.ext import ApplicationBuilder, ContextTypes, CommandHandler


async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await context.bot.send_message(
        chat_id=update.effective_chat.id,
        text="স্বাগতম Ibrahim Pulse Bot-এ!"
    )


async def services(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await context.bot.send_message(
        chat_id=update.effective_chat.id,
        text="আমাদের সেবা সমূহ : অ্যাপ ডেভেলপমেন্ট, ফটো এডিটিং ও ওয়েব ডিজাইন."
    )


if __name__ == '__main__':
    TOKEN = os.environ.get("TOKEN")
    application = ApplicationBuilder().token(TOKEN).build()

    application.add_handler(CommandHandler('start', start))
    application.add_handler(CommandHandler('services', services))

    application.run_polling()