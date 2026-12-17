import random

# ============================================================
# КӨМЕКШІ ФУНКЦИЯЛАР
# ============================================================

async def send(update, text):
    """Хабарлама жіберу."""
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
        f"Қалғаны: {profile.get('remains', 0)} мл"
    )


def load_data():
    
    return {}


# ============================================================
# МӘТІНДЕР
# ============================================================

MESSAGES = [
    "Керемет! 💪",
    "Осылай жалғастыр! 🔥",
    "Жарайсың! 👍"
]


# ============================================================
# HANDLERS
# ============================================================

async def about(update, context):
    await send(update, format_about())


async def motivate(update, context):
    await send(update, get_random_message(MESSAGES))


async def show_profile(update, context):
    user_id = str(update.effective_user.id)
    users = load_data()

    if user_id not in users:
        await send(update, "Алдымен /start командасын жаз.")
        return

    await send(update, format_profile(users[user_id]))


# ============================================================
# ОЙЫН ЖӘНЕ ЛИДЕРЛЕР КЕСТЕСІ
# ============================================================

games = {}
players = {} 

async def start_game(update, context):
    """Санды тап ойынын бастау."""
    user_id = update.effective_user.id

    number = get_random_number(1, 100)
    games[user_id] = number

    await send(
        update,
        "🎮 Мен 1 мен 100 аралығында сан жасырдым. Тап!"
    )


def build_leaderboard(players, top_n=5):
    """Жеңіс саны бойынша топ-N ойыншыны пішімделген түрде қайтару."""
    items = list(players.items())
    items.sort(key=lambda p: p[1]["wins"], reverse=True)
    top = items[:top_n]
    lines = ["🏆 Үздік ойыншылар"]
    for place, (user_id, data) in enumerate(top, start=1):
        lines.append(f"{place}. {data['name']} — {data['wins']} жеңіс")
    return "\n".join(lines)


def hall_of_fame(players, min_wins=3):
    """List comprehension: тек 3+ жеңісі барлар."""
    return [p["name"] for p in players.values() if p["wins"] >= min_wins]
