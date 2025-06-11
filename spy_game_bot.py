import telebot
import random

# Секретные фразы для игры
secret_phrases = [
    "Ночной клуб 🌙",
    "Кафе ☕",
    "Ресторан 🍽️",
    "Школа 📚",
    "Пляж 🏖️"
]

# Токен вашего бота
TOKEN = '7163785362:AAF7s3ctUmtSitNcWhkhJV0sDXhl0576EnE'

# Создаем объект бота
bot = telebot.TeleBot(TOKEN)

# Словарь для хранения пользователей, которые начали диалог
started_users = set()

# Множество для хранения уникальных ID участников игры
players = set()

# Администратор
YOUR_ADMIN_ID = 123456789  # Замените на настоящий ID администратора


# Функция для обработки команды /start
@bot.message_handler(commands=['start'])
def start_game(message):
    # Добавляем пользователя в список тех, кто написал боту
    started_users.add(message.from_user.id)
    bot.send_message(message.chat.id, "Добро пожаловать! Теперь вы можете использовать команду /join. 🤖")


# Функция для обработки команды /join
@bot.message_handler(commands=['join'])
def join_game(message):
    # Проверяем, написал ли пользователь боту команду /start
    if message.from_user.id not in started_users:
        bot.send_message(message.chat.id, "Пожалуйста, напишите команду /start для начала. 🚀")
        return

    # Если игрок уже присоединился, ничего не делаем
    if message.from_user.id in players:
        bot.send_message(message.chat.id, "Вы уже присоединились к игре! 🎮")
        return

    user_name = message.from_user.first_name  # Получаем имя пользователя

    # Добавляем пользователя в множество участников
    players.add(message.from_user.id)



    # Отправляем сообщение в группу
    bot.send_message(message.chat.id, f"{user_name} присоединился к игре! 🎉")

    # Проверяем, достигнуто ли минимальное количество игроков
    if len(players) >= 3:
        # Выбираем случайную секретную фразу
        secret_phrase = random.choice(secret_phrases)
        # Выбираем случайного шпиона
        mafia_player = random.choice(list(players))

        # Отправляем сообщения всем игрокам
        bot.send_message(message.chat.id, f"Ура! Мы набрали достаточное количество игроков, чтобы начать игру! 🎮")
        bot.send_message(message.chat.id,
                         f"Каждому из вас я назначил определенное место, и одному из игроков я назначил роль шпиона. 🕵️‍♂️")
        bot.send_message(message.chat.id, f"Ваша задача — найти шпиона среди нас! 🔍")

        # Отправляем личное сообщение шпиону
        bot.send_message(mafia_player, f"Ты шпион! 🕵️‍♂️")

        # Отправляем место всем игрокам, кроме шпиона
        for player_id in players:
            if player_id != mafia_player:
                bot.send_message(player_id, f"Ваше место: {secret_phrase} 🗺️")
    else:
        # Отправляем список всех игроков
        players_list = "\n".join([bot.get_chat_member(message.chat.id, player_id).user.first_name for player_id in players])
        bot.send_message(message.chat.id, f"Список участников игры: 👥\n{players_list}")

        missing_players = max(0, 3 - len(players))  # Необходимо минимум 3 игрока
        bot.send_message(message.chat.id, f"Не хватает еще {missing_players} игрока")


# Функция для обработки команды /reset (сбрасывает игру)
@bot.message_handler(commands=['reset'])
def reset_game(message):
    # Проверка на администратора
    if message.from_user.id != YOUR_ADMIN_ID:
        bot.send_message(message.chat.id, "Только администратор может сбросить игру. ⚠️")
        return

    # Очищаем список участников и других данных
    players.clear()
    started_users.clear()

    bot.send_message(message.chat.id, "Игра сброшена. Все участники могут присоединиться заново! 🔄")


# Запускаем бота
bot.polling()
