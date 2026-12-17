import os from telegram import Update from telegram.ext import ApplicationBuilder, ContextTypes, CommandHandler

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE): await context.bot.send_message(chat_id=update.effective_chat.id, text="স্বাগতম Ibrahim Pulse Bot-এ!")

async def services(update: Update, context: ContextTypes.DEFAULT_TYPE): await context.bot.send_message(chat_id=update.effective_chat.id, text="আমাদের সেবা সমূহ: অ্যাপ ডেভেলপমেন্ট, ফটো এডিটিং ও ওয়েব ডিজাইন.")

if name == 'main': TOKEN = "9050174164:AAEl__04EI_-879yvXxpStyHifdi6mo1hDI" application = ApplicationBuilder().token(TOKEN).build()

```

start_handler = CommandHandler('start', start)

services_handler = CommandHandler('services', services)

application.add_handler(start_handler)

application.add_handler(services_handler)

application.run_polling()

```
