import os
from dotenv import load_dotenv
from telegram import Update
from telegram.ext import ApplicationBuilder, CommandHandler, MessageHandler, ContextTypes, filters
from ai_detector_core import check_message

load_dotenv()
TOKEN = os.getenv("TELEGRAM_BOT_TOKEN")

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "Namaste! Send me any SMS or WhatsApp message (English, Telugu or Tenglish) "
        "and I will tell you if it looks like a scam."
    )

async def handle(update: Update, context: ContextTypes.DEFAULT_TYPE):
    text = update.message.text
    if not text or not text.strip():
        return
    try:
        result = check_message(text)
        icons = {"SCAM": "🚨", "SUSPICIOUS": "⚠️", "GENUINE": "✅"}
        icon = icons.get(result["verdict"], "")
        reasons = "\n".join("- " + r for r in result["reasons"])
        reply = f"{icon} {result['verdict']}\n\n{reasons}\n\nAdvice: {result['advice']}"
    except Exception:
        reply = "Sorry, I could not check this message right now. Please try again in a minute."
    await update.message.reply_text(reply)

app = ApplicationBuilder().token(TOKEN).build()
app.add_handler(CommandHandler("start", start))
app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle))
print("Bot is running. Press Ctrl + C to stop.")
app.run_polling()