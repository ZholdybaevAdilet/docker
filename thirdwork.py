import json
import os
import random
import sqlite3

from telegram import ReplyKeyboardMarkup, Update
from telegram.ext import (
    Application,
    CommandHandler,
    ContextTypes,
    MessageHandler,
    filters,
)

# ============================================================
# КӨМЕКШІ ФУНКЦИЯЛАР
# ============================================================


async def send(update: Update, text: str):
    """Хабарлама жіберу."""
    if update.message:
        await update.message.reply_text(text)


def get_random_message(source_list):
    """Тізімнен кездейсоқ хабарлама алу."""
    return random.choice(source_list)


def format_about():
    """Бот туралы ақпарат."""
    return (
        "💧 Мен су ішуді бақылауға көмектесетін ботпын!\n"
        "🎮 Сонымен қатар «Санды тап» ойыны бар.\n"
        "🐍 Python арқылы жасалған."
    )


def get_random_number(min_value, max_value):
    """Берілген аралықтан кездейсоқ сан алу."""
    return random.randint(min_value, max_value)


def format_profile(profile):
    """Профильді әдемі форматтау."""
    return (
        f"👤 Профиль\n\n"
        f"Аты: {profile.get('name', 'Көрсетілмеген')}\n"
        f"Күндік мақсат: {profile.get('target', 0)} мл\n"
        f"Қалғаны: {profile.get('remains', 0)} мл\n"
        f"🏆 Жеңістер: {profile.get('wins', 0)}"
    )


# ============================================================
# JSON ДЕРЕКТЕР (ФАЙЛМЕН ЖҰМЫС)
# ============================================================

FILE_NAME = "players.json"


def load_data():
    """Пайдаланушыларды JSON файлынан жүктеу ( try/except бар )."""
    try:
        with open(FILE_NAME, "r", encoding="utf-8") as file:
            return json.load(file)
    except (FileNotFoundError, json.JSONDecodeError):
        return {}


def save_data(data):
    """Деректерді JSON файлына сақтау ( try/except бар )."""
    try:
        with open(FILE_NAME, "w", encoding="utf-8") as file:
            json.dump(data, file, ensure_ascii=False, indent=2)
    except Exception as e:
        print(f"Деректерді сақтау кезінде қате шықты: {e}")


players = load_data()

def init_db():
    conn = sqlite3.connect("project.db")
    cursor = conn.cursor()

    cursor.execute('''
        CREATE TABLE IF NOT EXISTS items(
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name NEXT NOT NULL,
            count INTEGER
         )
''')
    conn.commit()
    conn.close()
    print("Базага косылдык")



# CRUD

#Create

def add_item(name: str, count: int):
    conn = sqlite3.connect("project.db")
    cursor = conn.cursor()

    cursor.execute("INSERT INTO items (name, count) VALUES (?, ?)" , (name, count))  
    conn.commit()
    conn.close()

#read

def get_all_items():
    conn = sqlite3.connect("project.db")
    cursor = conn.cursor()
    cursor.execute("SELECT name, count FROM items ORDER BY name")
    rows = cursor.fetchall()
    conn.close()
    return rows

 #update

def upfate_item(item_id: int, new_count: int):
    conn = sqlite3.connect("project.db")
    cursor = conn.cursor()
    cursor.execute("UPDATE items SET count=? WHERE id=?", (new_count, item_id))
    conn.commit()
    conn.close()

# delete 

def delete_item(item_id: int):
    conn = sqlite3.connect("project.db")
    cursor = conn.cursor()
    cursor.execute("DELETE FROM items WHERE id=?" , (item_id))
    conn.commit()
    conn.close()
    






# ============================================================
# МӘТІНДЕР ЖӘНЕ ЖАДТАҒЫ ОЙЫНДАР
# ============================================================

MESSAGES = [
    "Керемет! 💪",
    "Осылай жалғастыр! 🔥",
    "Жарайсың! 👍",
    "Сенің қолыңнан келеді! 🚀",
]

games = {}


# ============================================================
# /START
# ============================================================


async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Ботты іске қосу."""
    user_id = str(update.effective_user.id)
    name = update.effective_user.first_name

    users = load_data()

    if user_id not in users:
        users[user_id] = {
            "name": name,
            "target": 2000,
            "remains": 2000,
            "wins": 0,
        }
        save_data(users)

    keyboard = [
        ["👤 Профиль", "ℹ️ Бот туралы"],
        ["💪 Мотивация", "🎮 Санды тап"],
        ["🏆 Лидерлер", "⭐ Даңқ залы"],
    ]

    reply_keyboard = ReplyKeyboardMarkup(keyboard, resize_keyboard=True)

    await update.message.reply_text(
        f"Сәлем, {name}! 👋\n\n"
        "Ботқа қош келдің!\n"
        "Төмендегі батырмалардың бірін таңда:",
        reply_markup=reply_keyboard,
    )


# ============================================================
# БОТ ТУРАЛЫ ЖӘНЕ МОТИВАЦИЯ
# ============================================================


async def about(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await send(update, format_about())


async def motivate(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await send(update, get_random_message(MESSAGES))


async def show_profile(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user_id = str(update.effective_user.id)
    users = load_data()

    if user_id not in users:
        await send(update, "Алдымен /start командасын жаз.")
        return

    await send(update, format_profile(users[user_id]))


# ============================================================
# САНДЫ ТАП ОЙЫНЫ
# ============================================================


async def start_game(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Санды тап ойынын бастау."""
    user_id = update.effective_user.id
    number = get_random_number(1, 100)

    games[user_id] = number

    await send(
        update, "🎮 Мен 1 мен 100 аралығында сан жасырдым.\nТап! Сан жібер."
    )


async def guess_number(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Пайдаланушы енгізген санды тексеру."""
    user_id = update.effective_user.id

    if user_id not in games:
        return False

    text = update.message.text.strip()

    if not text.isdigit():
        return False

    guess = int(text)
    number = games[user_id]

    if guess < 1 or guess > 100:
        await send(update, "❗ 1 мен 100 аралығындағы сан енгіз.")
        return True

    if guess < number:
        await send(update, "📈 Мен жасырған сан бұдан үлкен.")
    elif guess > number:
        await send(update, "📉 Мен жасырған сан бұдан кіші.")
    else:
        await send(
            update, f"🎉 Дұрыс! Сан {number} болды!\n🏆 Сен жеңдің!"
        )

        user_id_str = str(user_id)
        users = load_data()

        if user_id_str not in users:
            users[user_id_str] = {
                "name": update.effective_user.first_name,
                "target": 2000,
                "remains": 2000,
                "wins": 0,
            }

        users[user_id_str]["wins"] = users[user_id_str].get("wins", 0) + 1
        save_data(users)

        del games[user_id]

    return True


# ============================================================
# ЛИДЕРЛЕР КЕСТЕСІ ЖӘНЕ ДАҢҚ ЗАЛЫ
# ============================================================


def build_leaderboard(players, top_n=5):
    items = list(players.items())
    items.sort(key=lambda p: p[1].get("wins", 0), reverse=True)

    top = items[:top_n]
    lines = ["🏆 Үздік ойыншылар\n"]

    if not top:
        lines.append("Әзірге ойыншылар жоқ.")
        return "\n".join(lines)

    for place, (user_id, data) in enumerate(top, start=1):
        lines.append(f"{place}. {data['name']} — {data.get('wins', 0)} жеңіс")

    return "\n".join(lines)


async def show_leaderboard(
    update: Update, context: ContextTypes.DEFAULT_TYPE
):
    users = load_data()
    if not users:
        await send(update, "🏆 Әзірге лидерлер жоқ.")
        return

    text = build_leaderboard(users)
    await send(update, text)


def hall_of_fame(players, min_wins=3):
    return [p["name"] for p in players.values() if p.get("wins", 0) >= min_wins]


async def show_hall_of_fame(
    update: Update, context: ContextTypes.DEFAULT_TYPE
):
    users = load_data()
    famous_players = hall_of_fame(users)

    if not famous_players:
        await send(
            update,
            "⭐ Даңқ залында әзірге ешкім жоқ.\nКемінде 3 рет жең!",
        )
        return

    text = "⭐ ДАҢҚ ЗАЛЫ\n\n"
    for i, name in enumerate(famous_players, start=1):
        text += f"{i}. {name}\n"

    await send(update, text)


# ============================================================
# БАТЫРМАЛАР ЖӘНЕ ТЕКСТІ ӨҢДЕУ
# ============================================================


async def text_handler(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Барлық мәтіндік хабарламаларды өңдеу (Батырмалар + Сандар)."""
    text = update.message.text.strip()

    if text.isdigit():
        is_game_message = await guess_number(update, context)
        if is_game_message:
            return

    if text == "👤 Профиль":
        await show_profile(update, context)
    elif text == "ℹ️ Бот туралы":
        await about(update, context)
    elif text == "💪 Мотивация":
        await motivate(update, context)
    elif text == "🎮 Санды тап":
        await start_game(update, context)
    elif text == "🏆 Лидерлер":
        await show_leaderboard(update, context)
    elif text == "⭐ Даңқ залы":
        await show_hall_of_fame(update, context)

async def add_commad(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if len(context.args)> 2:
        await update.message.reply_text("заттың атын және санын енгіз")
        return

    name = ''.join(context.args[:-1])
    try:
        count = int(context.args[-1])
    except ValueError:
        await update.message.reply_text("Заттың санын сан ретіне енгізіңіз")
        return

    add_item(name, count)

    await update.massage.reply_text("Дректер базасына {name}({count}шт)қосылды")
async def list_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    items = get_all_items()

    if not items:
        await update.massage.reply_text("Ақпарат жоқ")
        return 

    text = "Деректер базасының ақпараты \n"

    for name, count in items:
        text += f" - {name} - {count} дана \n"
        
    await update.massage.reply_text(text)



    
# ============================================================
# БОТТЫ ІСКЕ ҚОСУ
# ============================================================

TOKEN = "8675396543:AAFtwByFZcnxTdgLLSOBGxEzdOfBGV_kqKw"


def main():
    init_db()
    application = Application.builder().token(TOKEN).build()

    # Командалар
    application.add_handler(CommandHandler("start", start))
    application.add_handler(CommandHandler("about", about))
    application.add_handler(CommandHandler("profile", show_profile))
    application.add_handler(CommandHandler("game", start_game))
    application.add_handler(CommandHandler("leaders", show_leaderboard))
    application.add_handler(CommandHandler ("add", add_command)) 
    application.add_handler(CommandHandler("list", list_command))

    application.add_handler(
        MessageHandler(filters.TEXT & ~filters.COMMAND, text_handler)
    )

    print("🤖 Бот іске қосылды!")
    application.run_polling()



    if __name__ == "__main__":
       main()