import json
import os
from dotenv import load_dotenv
from telegram import Update
from telegram.ext import (
    Application,
    CommandHandler,
    MessageHandler,
    ConversationHandler,
    ContextTypes,
    filters,
)

load_dotenv()
TOKEN = os.environ.get('TOKEN')
# Пайдаланушылардың барлық деректері осы жерде сақталады
user_data = {}

# Сөйлесу кезеңдері
ASK_NAME, ASK_COLOR = range(2)


# -------------------- JSON-пен жұмыс --------------------

def load_data():
    """Файлдан деректерді жүктеу"""
    global user_data
    if os.path.exists("user.json"):
        try:
            with open("user.json", "r", encoding="utf-8") as f:
                user_data = json.load(f)
        except json.JSONDecodeError:
            # Файл бос немесе қате болса, бос сөздікпен бастаймыз
            user_data = {}
    else:
        user_data = {}


def save_data():
    """Деректерді файлға сақтау"""
    with open("user.json", "w", encoding="utf-8") as f:
        json.dump(user_data, f, ensure_ascii=False, indent=4)


# -------------------- /start --------------------

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Пайдаланушыдан атын сұрайды"""
    await update.message.reply_text("Сәлем! Атыңды жаз:")
    return ASK_NAME


async def get_name(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Атын уақытша сақтап, түсін сұрайды"""
    context.user_data["name"] = update.message.text
    await update.message.reply_text("Сүйікті түсің қандай?")
    return ASK_COLOR


async def get_color(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Түсін алып, JSON файлана сақтайды"""
    user_id = str(update.effective_user.id)

    user_data[user_id] = {
        "name": context.user_data["name"],
        "color": update.message.text,
    }

    save_data()

    await update.message.reply_text(
        f"Профиль сақталды!\n\n"
        f"Атың: {user_data[user_id]['name']}\n"
        f"Түсің: {user_data[user_id]['color']}"
    )

    return ConversationHandler.END


# -------------------- /profile --------------------

async def profile(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Сақталған профильді көрсету"""
    user_id = str(update.effective_user.id)

    if user_id in user_data:
        user_prof = user_data[user_id]
        await update.message.reply_text(
            f"Сенің профилің:\n\n"
            f"Атың: {user_prof['name']}\n"
            f"Түсің: {user_prof['color']}"
        )
    else:
        await update.message.reply_text(
            "Профиль табылмады. /start командасын басып қайта толтыр."
        )


# -------------------- Болдырмау --------------------

async def cancel(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Сөйлесуді тоқтату"""
    await update.message.reply_text("Әрекет тоқтатылды.")
    return ConversationHandler.END


# -------------------- Негізгі функция --------------------

def main():
    # Бот іске қосылғанда файлдан деректерді жүктейміз
    load_data()
    TOKEN = os.getenv("TOKEN")
    app = Application.builder().token(TOKEN).build()

    conv_handler = ConversationHandler(
        entry_points=[CommandHandler("start", start)],
        states={
            ASK_NAME: [MessageHandler(filters.TEXT & ~filters.COMMAND, get_name)],
            ASK_COLOR: [MessageHandler(filters.TEXT & ~filters.COMMAND, get_color)],
        },
        fallbacks=[CommandHandler("cancel", cancel)],
    )

    app.add_handler(conv_handler)
    app.add_handler(CommandHandler("profile", profile))

    print("Бот іске қосылды...")
    app.run_polling()


if __name__ == "__main__":
    main()