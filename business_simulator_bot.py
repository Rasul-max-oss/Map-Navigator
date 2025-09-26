import telebot
from telebot import types
import random

# Токен вашего бота
bot = telebot.TeleBot("7404655727:AAHIZ69k4wDH992NYqoBq9WnT2lV1mWOdv8")

# Состояние игрока
money = 1000     # начальный капитал
inventory = 0    # количество товаров на складе
profit = 0       # общая прибыль
selected_business = None  # выбранный бизнес

# Цены и товары в зависимости от бизнеса
business_data = {
    "Кафе ☕": {
        "product": "кофе",
        "buy_price": 30,
        "sell_price": 70,
        "emoji": "☕"
    },
    "Магазин одежды 👗": {
        "product": "рубашка",
        "buy_price": 200,
        "sell_price": 350,
        "emoji": "👗"
    },
    "Интернет-магазин 🛒": {
        "product": "наушники",
        "buy_price": 400,
        "sell_price": 600,
        "emoji": "🎧"
    }
}
#ддддддд
# Случайные события
random_events = [
    "🌤️ Хорошая погода — спрос увеличен!",
    "🌧️ Плохая погода — спрос снижен.",
    "💥 Горячая распродажа! Все цены снижены на 10%.",
    "🚨 Кража в магазине! Вы потеряли 5 единиц товара.",
    "🎉 Праздник в городе — вы получили +50 к прибыли!",
    "📉 Кризис — все товары дешевле на 15%",
    "📈 Подорожание — закупочные цены увеличились на 10%"
]

# --- Главная клавиатура ---
def get_main_keyboard():
    markup = types.ReplyKeyboardMarkup(resize_keyboard=True)
    btn_cafe = types.KeyboardButton("Кафе ☕")
    btn_shop = types.KeyboardButton("Магазин одежды 👗")
    btn_online = types.KeyboardButton("Интернет-магазин 🛒")
    markup.add(btn_cafe, btn_shop, btn_online)
    return markup

# --- Клавиатура действий ---
def get_action_keyboard():
    markup = types.ReplyKeyboardMarkup(resize_keyboard=True)
    btn_buy = types.KeyboardButton("🛒 Купить товар")
    btn_sell = types.KeyboardButton("🛍️ Продать товар")
    btn_stats = types.KeyboardButton("📊 Статистика")
    btn_work = types.KeyboardButton("💼 Работа")
    btn_back = types.KeyboardButton("🔙 Назад")
    markup.add(btn_buy, btn_sell, btn_stats, btn_work, btn_back)
    return markup

# --- Команда /start ---
@bot.message_handler(commands=["start"])
def start(message):
    bot.send_message(message.chat.id, "Добро пожаловать в *Бизнес-симулятор*! 🎮\nВыберите тип бизнеса:", reply_markup=get_main_keyboard())

# --- Выбор бизнеса ---
@bot.message_handler(func=lambda message: message.text in business_data.keys())
def choose_business(message):
    global selected_business
    selected_business = message.text
    bot.send_message(message.chat.id, f"Вы выбрали: {selected_business} 🎯")
    bot.send_message(message.chat.id, "Выберите действие:", reply_markup=get_action_keyboard())

# --- Купить товар ---
@bot.message_handler(func=lambda message: message.text == "🛒 Купить товар")
def buy_product(message):
    if not selected_business:
        bot.send_message(message.chat.id, "Сначала выберите тип бизнеса.")
        return

    product_info = business_data[selected_business]
    product_name = product_info["product"]
    price = product_info["buy_price"]

    msg = bot.send_message(message.chat.id, f"Сколько {product_name} вы хотите купить? Цена за штуку: {price}$")
    bot.register_next_step_handler(msg, process_buy_step, product_info)

def process_buy_step(message, product_info):
    try:
        quantity = int(message.text)
        price = product_info["buy_price"]
        total_cost = quantity * price
        global money, inventory

        if money >= total_cost:
            money -= total_cost
            inventory += quantity
            bot.send_message(message.chat.id, f"Вы купили {quantity} {product_info['product']} за {total_cost}$")
        else:
            bot.send_message(message.chat.id, "Недостаточно денег!")
    except:
        bot.send_message(message.chat.id, "Введите корректное число.")

# --- Продать товар ---
@bot.message_handler(func=lambda message: message.text == "🛍️ Продать товар")
def sell_product(message):
    if not selected_business:
        bot.send_message(message.chat.id, "Сначала выберите тип бизнеса.")
        return

    if inventory <= 0:
        bot.send_message(message.chat.id, "Нет товаров на складе.")
        return

    product_info = business_data[selected_business]
    price = product_info["sell_price"]

    msg = bot.send_message(message.chat.id, f"Сколько {product_info['product']} вы хотите продать? Цена за штуку: {price}$")
    bot.register_next_step_handler(msg, process_sell_step, product_info)

def process_sell_step(message, product_info):
    try:
        quantity = int(message.text)
        price = product_info["sell_price"]
        global money, inventory, profit

        if quantity > inventory:
            quantity = inventory

        income = quantity * price
        money += income
        profit += income
        inventory -= quantity

        bot.send_message(message.chat.id, f"Вы продали {quantity} {product_info['product']} за {income}$")
    except:
        bot.send_message(message.chat.id, "Введите корректное число.")

# --- Статистика ---
@bot.message_handler(func=lambda message: message.text == "📊 Статистика")
def show_stats(message):
    event = random.choice(random_events)
    bot.send_message(message.chat.id, f"🎲 Событие дня: {event}")

    # Изменения из-за события
    global money, inventory, profit

    if "погода — спрос увеличен" in event:
        profit += 50
        money += 50
    elif "погода — спрос снижен" in event:
        profit -= 20
        money -= 20
    elif "Кража" in event:
        lost = min(5, inventory)
        inventory -= lost
    elif "Праздник" in event:
        money += 50
        profit += 50
    elif "Кризис" in event:
        profit -= 30
        money -= 30
    elif "Подорожание" in event:
        for key in business_data:
            business_data[key]["buy_price"] = int(business_data[key]["buy_price"] * 1.1)

    stats_text = (
        f"💰 Баланс: {money}$\n"
        f"📦 Инвентарь: {inventory} шт.\n"
        f"📈 Прибыль: {profit}$\n"
        f"💼 Бизнес: {selected_business or 'Не выбран'}"
    )
    bot.send_message(message.chat.id, stats_text)

# --- Работа ---
@bot.message_handler(func=lambda message: message.text == "💼 Работа")
def work(message):
    earnings = random.randint(50, 150)
    global money
    money += earnings
    bot.send_message(message.chat.id, f"Вы поработали и заработали {earnings}$!")

# --- Назад ---
@bot.message_handler(func=lambda message: message.text == "🔙 Назад")
def go_back(message):
    bot.send_message(message.chat.id, "Выберите тип бизнеса:", reply_markup=get_main_keyboard())

# --- Запуск бота ---
bot.polling(none_stop=True)