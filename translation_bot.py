import telebot
from telebot import types
from googletrans import Translator
bot = telebot.TeleBot("TOKEN")


#обработчик старт
# Обработчик команды /start
@bot.message_handler(commands=['start'])
def start(message):
    inline_clava = types.InlineKeyboardMarkup(row_width=2)
    button1 = types.InlineKeyboardButton(text="English", callback_data='en')
    button2 = types.InlineKeyboardButton(text="Русский", callback_data='ru')
    button3 = types.InlineKeyboardButton(text="中文", callback_data='zh-cn')
    inline_clava.add(button1, button2, button3)
    bot.send_message(message.chat.id, "Привет! Я бот-переводчик. Выберите язык для перевода:", reply_markup=inline_clava)


# Обработчик инлайн кнопок
@bot.callback_query_handler(func=lambda call: True)
def handle_language_selection(call):
    language = call.data
    bot.send_message(call.message.chat.id,"Отправьте текст который хотите перевести")
    bot.send_message(call.message.chat.id, "EN, RU, ZH-CN")

    # Сохраняем язык выбора в память
    bot.register_next_step_handler(call.message, ltext,  language )


def ltext(message, language):
    text = message.text

    # Переводим текст на выбранный язык
    translator = Translator()#тут
    translation = translator.translate(text, dest=language)

    bot.send_message(message.chat.id, f"Перевод на {language.upper()}:\n\n{translation.text}")

    inline_clava = types.InlineKeyboardMarkup(row_width=2)
    button1 = types.InlineKeyboardButton(text="English", callback_data='en')
    button2 = types.InlineKeyboardButton(text="Русский", callback_data='ru')
    button3 = types.InlineKeyboardButton(text="中文", callback_data='zh-cn')
    inline_clava.add(button1,button2,button3)#тут

    # Предлагаем снова выбрать язык
    bot.send_message(
        message.chat.id,
        "Хотите перевести текст на другой язык? Выберите язык:",
        reply_markup=inline_clava
    )

# Запуск бота
bot.polling()




