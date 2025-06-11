import telebot
import random

# Токен вашего бота
TOKEN = 'YOUR_BOT_TOKEN'
bot = telebot.TeleBot(TOKEN)

# Переменная для хранения загаданного числа
secret_number = None

# Обработчик команды /start или /play
@bot.message_handler(commands=['start', 'play'])
def start_game(message):
    global secret_number
    secret_number = random.randint(1, 100)  # Генерируем случайное число от 1 до 100
    bot.send_message(message.chat.id, "Я загадал число от 1 до 100. Попробуй угадать!")

# Обработчик всех сообщений
@bot.message_handler(func=lambda message: True)
def guess_number(message):
    if not secret_number:
        bot.send_message(message.chat.id, "Начни игру командой /play")
        return

    try:
        guess = int(message.text)  # Преобразуем входное сообщение в целое число
    except:
        bot.reply_to(message, "Введите число!")
        return

    if guess == secret_number:
        bot.send_message(message.chat.id, f"🎉 Правильно! Это было {secret_number}.")
    elif guess < secret_number:
        bot.send_message(message.chat.id, "Загаданное число больше.")
    else:
        bot.send_message(message.chat.id, "Загаданное число меньше.")

# Запуск бота
bot.polling()