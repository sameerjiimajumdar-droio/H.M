import requests
from telegram import Update
from telegram.ext import ApplicationBuilder, MessageHandler, ContextTypes, filters

# ===== CONFIG =====
BOT_TOKEN = "8549301128:AAFM4oqDvy8hPtCo6XV1_LjrPrLMPM01RL0"
API_URL = "https://number-to-owner.vercel.app/info?name=916395954711"

# ===== MESSAGE HANDLER =====
async def handle_message(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user_text = update.message.text

    # API ko data bhejna
    payload = {
        "message": user_text,
        "user_id": update.message.from_user.id
    }

    headers = {
        "Content-Type": "application/json",
        "Authorization": f"Bearer {API_KEY}"  # optional
    }

    try:
        response = requests.post(API_URL, json=payload, headers=headers, timeout=10)
        api_reply = response.json().get("reply", "API se response nahi aaya")

    except Exception as e:
        api_reply = f"number change API  {e}"

    # User ko API ka reply bhejna
    await update.message.reply_text(api_reply)

# ===== MAIN =====
if __name__ == "__main__":
    app = ApplicationBuilder().token(BOT_TOKEN).build()
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_message))
    print("🤖 Bot chal raha hai...")
    app.run_polling()
