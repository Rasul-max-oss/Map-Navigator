import telebot
import random
from telebot import types

bot = telebot.TeleBot("7404655727:AAHIZ69k4wDH992NYqoBq9WnT2lV1mWOdv8")

# Список возможных выборов с соответствующими смайликами
choices = ['🪨 Камень', '✂️ Ножницы', '📄 Бумага']

# Функция для начала игры
@bot.message_handler(commands=['start'])
def start_game(message):
    # Создаем инлайн-кнопки для выбора
    clava = types.ReplyKeyboardMarkup(resize_keyboard=True)
    item1 = types.KeyboardButton("🪨 Камень")
    item2 = types.KeyboardButton("✂️ Ножницы")
    item3 = types.KeyboardButton("📄 Бумага")

    clava.add(item1,item2,item3)

    bot.reply_to(message, "Привет! Давай сыграем в Камень, Ножницы, Бумага."
                          "\nВыбери свой вариант:", reply_markup=clava)


@bot.message_handler(func=lambda message: True)
def play_game(message):
    user_choice = message.text  # Получаем выбор пользователя (смайлик + название)

    if user_choice not  in choices:
        bot.reply_to(message, "Пожалуйста, выбери один из вариантов:"
                              " 🪨 Камень, ✂️ Ножницы или 📄 Бумага.")
        return

    bot_choice = random.choice(choices) # Бот выбирает случайный вариант

    if user_choice == bot_choice:
        result = "Ничья! 🤝"

    elif (user_choice == '🪨 Камень' and bot_choice == '✂️ Ножницы') or \
            (user_choice == '✂️ Ножницы' and bot_choice == '📄 Бумага') or \
            (user_choice == '📄 Бумага' and bot_choice == '🪨 Камень'):
        result = "Ты победил! 🎉"
    else:
        result = "Ты проиграл! 😢"

    bot.reply_to(message, f"Ты выбрал: {user_choice}\n Бот выбрал:{bot_choice}\n Результат:{result}")
    clava = types.ReplyKeyboardMarkup(resize_keyboard=True)
    item1 = types.KeyboardButton("🪨 Камень")
    item2 = types.KeyboardButton("✂️ Ножницы")
    item3 = types.KeyboardButton("📄 Бумага")

    clava.add(item1, item2, item3)
    bot.reply_to(message,"Сыграем еще?)",reply_markup=clava)



bot.polling()
