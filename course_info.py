import telebot
from telebot import types

bot = telebot.TeleBot('7404655727:AAHIZ69k4wDH992NYqoBq9WnT2lV1mWOdv8')

@bot.message_handler(commands=['start'])
def start(message):
    clava = types.ReplyKeyboardMarkup(resize_keyboard=True, row_width=2)

    games = types.KeyboardButton('Создание игр 🎮')
    mobie_app = types.KeyboardButton('Мобильные приложения📱')
    computer_app = types.KeyboardButton('Софт для компьютеров 💻')
    artificial_intelligence = types.KeyboardButton('Искуственный интелект 🤖')
    web = types.KeyboardButton('Веб-разработка 🌐')
    data = types.KeyboardButton('Обработка данных 📊')

    clava.add(games, mobie_app, computer_app, artificial_intelligence, web, data)

    send_mess = f"<b>Привет 👋</b> \n Какое направление тебя интересует?"

    bot.send_message(message.chat.id, send_mess, parse_mode='html', reply_markup=clava)


@bot.message_handler(func=lambda message: message.text == "Создание игр 🎮")
def show_games(message):
    clava = types.ReplyKeyboardMarkup(resize_keyboard=True, row_width=5)

    btn1 = types.KeyboardButton('Под мобильные телефоны 📱')
    btn2 = types.KeyboardButton('Компьютеры и консоли 🖥')
    btn3 = types.KeyboardButton('Виртуальная реальность 👓')
    btn4 = types.KeyboardButton('Веб-игра 🌐')
    btn5 = types.KeyboardButton("Вернуться назад")

    clava.add(btn1,btn2,btn3,btn4,btn5)

    final_message = "Отлично, геймдев крутая тема\nПод что хочется разрабатывать?"

    bot.send_message(message.chat.id, final_message, parse_mode='html', reply_markup=clava)

@bot.message_handler(func=lambda message: message.text == "Под мобильные телефоны 📱")
def show_mobile(message):
    inline_clava = types.InlineKeyboardMarkup()
    unity = types.InlineKeyboardButton("Посмотреть курсы по Unity", url="https://itproger.com/tag/unity")

    inline_clava.add(unity)

    final_message = "Для разработки игр под мобильные устройства \
			зачастую используется игровой движок <b>Unity</b>"

    bot.send_message(message.chat.id, final_message, parse_mode='html', reply_markup=inline_clava)


@bot.message_handler(func=lambda message: message.text == "Вернуться назад")
def back(message):
    start(message)





bot.polling()
