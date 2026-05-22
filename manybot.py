from telegram import Update
from telegram.ext import ApplicationBuilder, CommandHandler, MessageHandler, filters, ContextTypes

TOKEN = "8787748599:AAEUOQH-Uj4NkX1MqH5SCJraZj_y5CHDpQ4"

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("Salom! Men botman!")

async def javob(update: Update, context: ContextTypes.DEFAULT_TYPE):
    matn = update.message.text
    await update.message.reply_text(f"Siz yozdingiz: {matn}")

app = ApplicationBuilder().token(TOKEN).build()
app.add_handler(CommandHandler("start", start))
app.add_handler(MessageHandler(filters.TEXT, javob))

print("Bot ishlamoqda...")
app.run_polling()
