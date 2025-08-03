from telegram import Update
from telegram.ext import ApplicationBuilder, CommandHandler, MessageHandler, ContextTypes, filters

API_TOKEN = "7578897363:AAEXoPEnYclUsLGgo59Rmn8sbzj3__UoDik"

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("Привет! Я ИИ-бот.")

async def help_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("Я могу отвечать на сообщения. Просто напиши что-нибудь!")

async def handle_message(update: Update, context: ContextTypes.DEFAULT_TYPE):
    text = update.message.text.lower()

    if "привет" in text:
        await update.message.reply_text("Привет-привет!")
    elif "что ты умеешь" in text:
        await update.message.reply_text("Я могу отвечать на сообщения!")
    elif "как дела" in text:
        await update.message.reply_text("У меня всё отлично! А у тебя как?")
    else:
        await update.message.reply_text(f"Ты сказал: {update.message.text}")

if __name__ == "__main__":
    app = ApplicationBuilder().token(API_TOKEN).build()

    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("help", help_command))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_message))

    print("Бот запущен...")
    app.run_polling()



