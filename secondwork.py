import random
from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import (
    Application,
    CommandHandler,
    CallbackQueryHandler,
    ContextTypes,
)

TOKEN = "8675396543:AAFtwByFZcnxTdgLLSOBGxEzdOfBGV_kqKw"

# Анекдоттар
jokes = [
    "🤣 Мұғалім: – Неге сабаққа кешіктің?\nОқушы: – Түсімде мектепке келіп қойдым деп ойладым.",
    "😂 Дәрігер: – Темекі шегесіз бе?\nНауқас: – Жоқ.\n– Ішімдік ішесіз бе?\n– Жоқ.\n– Сонда мақтанатын неңіз бар?",
    "😄 Әкесі: – Бес алдың ба?\nБаласы: – Жоқ, төрт алдым.\n– Неге?\n– Бестік таусылып қалыпты.",
    "🤣 Досы: – Интернетің қалай?\n– Жылдам.\n– Қаншалықты?\n– Видеоны жүктеп болғанша шай ішіп үлгеремін.",
    "😂 Бағдарламашы дүкенге кіріп:\n– Бір нан, егер жұмыртқа болса, он дана нан беріңіз."
]

# Биологиялық факторлар
bio_factors = [
    "🧬 Тұқымқуалаушылық – адамның белгілері ата-анасынан беріледі.",
    "👶 Жас – ағзаның дамуына әсер етеді.",
    "👨 Жыныс – адамның биологиялық ерекшеліктерінің бірі.",
    "🩸 Қан тобы – тұқымқуалау арқылы анықталады.",
    "🧠 Иммунитет – ағзаны аурулардан қорғайды.",
    "💪 Денсаулық – маңызды биологиялық фактор."
]

# /start
async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    keyboard = [
        [InlineKeyboardButton("🤖 Бот туралы", callback_data="about")],
        [InlineKeyboardButton("🤣 Анекдот", callback_data="joke")],
        [InlineKeyboardButton("🧬 Биологиялық фактор", callback_data="bio")],
        [InlineKeyboardButton("👨‍💻 Автор", callback_data="author")]
    ]

    reply_markup = InlineKeyboardMarkup(keyboard)

    await update.message.reply_text(
        "👋 Қош келдіңіз!\n\nТөмендегі батырмалардың бірін таңдаңыз:",
        reply_markup=reply_markup
    )

# Батырмаларды өңдеу
async def button(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()

    if query.data == "about":
        text = (
            "🤖 Бұл бот анекдоттар айтып, адамның биологиялық факторлары туралы ақпарат береді."
        )

    elif query.data == "joke":
        text = random.choice(jokes)

    elif query.data == "bio":
        text = random.choice(bio_factors)

    elif query.data == "author":
        text = (
            "👨‍💻 Автор: Zholdybaev Adilet\n"
             )

    else:
        text = "🤷 Команданы түсінбедім."

    await query.edit_message_text(text)

# Негізгі функция
def main():
    app = Application.builder().token(TOKEN).build()

    app.add_handler(CommandHandler("start", start))
    app.add_handler(CallbackQueryHandler(button))

    print("✅ Бот іске қосылды...")
    app.run_polling()

if __name__ == "__main__":
    main()