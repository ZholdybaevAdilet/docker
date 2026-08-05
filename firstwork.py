from telegram import Update
from telegram.ext import Application, MessageHandler, ContextTypes, filters

TOKEN = "8675396543:AAFtwByFZcnxTdgLLSOBGxEzdOfBGV_kqKw"

async def meme(update: Update, context: ContextTypes.DEFAULT_TYPE):

    if not update.message or not update.message.text:
        return

    text = update.message.text.lower()

    if text == "мысықтар":
        await update.message.reply_photo(
            photo="https://cataas.com/cat"
        )
    elif text == "иттер":
        await update.message.reply_photo(
            photo="https://i.imgur.com/W89e4qX.jpeg"
        )
    elif text == "мультик":
        await update.message.reply_photo(
            photo="https://i.imgur.com/rd4K81Y.png"
        )
    else:
        await update.message.reply_text(f'"{update.message.text}" туралы мем іздеп жатырмын...')


app = Application.builder().token(TOKEN).build()

app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, meme))

app.run_polling()
