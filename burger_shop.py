import telebot
from telebot import types

bot = telebot.TeleBot("TOKEN")

user_data = {}


# Функция добавления товара в корзину
def add_to_cart(user_id, item_name, price):
    user_data.setdefault(user_id, {"cart": [], "total": 0})
    product = {"name": item_name, "price": price}
    user_data[user_id]['cart'].append(product)

    # Пересчитываем общую стоимость
    total = sum(item['price'] for item in user_data[user_id]["cart"])
    user_data[user_id]['total'] = total


# Обработчик добавления товара в корзину
@bot.callback_query_handler(func=lambda call: call.data.startswith("add_to_cart"))
def callback_inline(call):
    item_name = call.data.split(":")[1]  # Получаем название товара из данных callback
    price = int(call.data.split(":")[2])  # Получаем цену товара
    user_id = call.message.chat.id

    add_to_cart(user_id, item_name, price)

    bot.send_message(call.message.chat.id, f"Товар '{item_name}' успешно добавлен в корзину!")
    bot.answer_callback_query(call.id)  # Обязательно для того, чтобы избежать ошибок


# Обработчик команды "Корзина 🛒"
@bot.message_handler(func=lambda message: message.text == "Корзина 🛒")
def show_cart(message):
    # Получаем уникальный ID пользователя (chat.id)
    user_id = message.chat.id

    # Получаем корзину пользователя из словаря, если корзина пустая, то вернется пустой список
    cart = user_data.get(user_id, {}).get("cart", [])

    # Если корзина не пустая, то отображаем содержимое
    if cart:
        # Формируем строку с товаром и ценой для каждого элемента в корзине
        cart_items = "\n".join([f"{item['name']} - {item['price']} ₽" for item in cart])

        # Получаем общую стоимость товаров в корзине
        total_price = user_data[user_id]['total']

        # Отправляем сообщение с перечнем товаров и итоговой ценой
        bot.send_message(message.chat.id, f"В вашей корзине:\n{cart_items}\n\nИтоговая цена: {total_price} ₽")
    else:
        # Если корзина пуста, отправляем сообщение, что корзина пустая
        bot.send_message(message.chat.id, "Ваша корзина пуста.")


# Функция возврата на предыдущую страницу
@bot.message_handler(func=lambda message: message.text == "Назад 🔙")
def back(message):
    show_products(message)  # возвращаемся назад


# Стартовое сообщение и клавиатура
@bot.message_handler(commands=["start"])
def start(message):
    clava = types.ReplyKeyboardMarkup(resize_keyboard=True)
    button1 = types.KeyboardButton("Посмотреть товары")
    clava.add(button1)

    bot.reply_to(message, "Привет! Добро пожаловать в наш интернет магазин.")
    bot.reply_to(message, "Чтобы посмотреть товары нажми на кнопку", reply_markup=clava)


# Показать товары
@bot.message_handler(func=lambda message: message.text == "Посмотреть товары")
def show_products(message):
    clava = types.ReplyKeyboardMarkup(resize_keyboard=True)

    button1 = types.KeyboardButton("Бургеры 🍔")
    button2 = types.KeyboardButton("Пицца 🍕")
    button3 = types.KeyboardButton("Напитки 🥤")
    button4 = types.KeyboardButton("Назад 🔙")
    button5 = types.KeyboardButton("Корзина 🛒")

    clava.add(button1, button2, button3, button4, button5)

    bot.reply_to(message, "Выберите категорию из меню:", reply_markup=clava)


# Бургеры
@bot.message_handler(func=lambda message: message.text == "Бургеры 🍔")
def burger_info(message):
    clava = types.ReplyKeyboardMarkup(resize_keyboard=True)
    button1 = types.KeyboardButton("Классический бургер 🍔")
    button2 = types.KeyboardButton("Чизбургер 🧀🍔")
    button3 = types.KeyboardButton("Вегетарианский бургер 🥗🍔")
    button4 = types.KeyboardButton("Назад 🔙")

    clava.add(button1, button2, button3, button4)
    bot.reply_to(message, "Вот наши бургеры. Выберите один, чтобы узнать больше:", reply_markup=clava)




# Чизбургер описание
@bot.message_handler(func=lambda message: message.text == "Чизбургер 🧀🍔")
def burger_description(message):
    description = "Чизбургер 🧀🍔: Классический бургер с расплавленным сыром и сочной говядиной." \
                  " Отличный выбор для любителей сыра!"
    price = 350
    image_url = "https://californiadiner.ru/catalog/dvoynoy-chizburger-double-cheeseburger.jpg"
    bot.send_photo(message.chat.id, image_url)
    bot.send_message(message.chat.id, f"{description}\nЦена: {price} ₽")

    inline_clava = types.InlineKeyboardMarkup()
    button1 = types.InlineKeyboardButton(text="Добавить в корзину",
                                         callback_data=f"add_to_cart:Чизбургер 🧀🍔:{price}")
    inline_clava.add(button1)
    bot.send_message(message.chat.id, "Чтобы добавить товар нажмите на кнопку",
                     reply_markup=inline_clava)


# Пицца Маргарита
@bot.message_handler(func=lambda message: message.text == "Маргарита 🍕")
def margarita_pizza(message):
    description = "Маргарита 🍕: Классическая пицца с томатным соусом, моцареллой и базиликом."
    price = 450
    image_url = "https://example.com/margarita_pizza.jpg"  # Укажите актуальную ссылку на изображение
    bot.send_photo(message.chat.id, image_url)
    bot.send_message(message.chat.id, f"{description}\nЦена: {price} ₽")

    inline_clava = types.InlineKeyboardMarkup()
    button1 = types.InlineKeyboardButton(text="Добавить в корзину", callback_data=f"add_to_cart:Маргарита 🍕:{price}")
    inline_clava.add(button1)
    bot.send_message(message.chat.id, "Чтобы добавить товар нажмите на кнопку", reply_markup=inline_clava)


# Напиток Кола
@bot.message_handler(func=lambda message: message.text == "Кола 🥤")
def cola_drink(message):
    description = "Кола 🥤: Популярный напиток, который идеально подходит к любому блюду!"
    price = 150
    image_url = "https://example.com/cola.jpg"  # Укажите актуальную ссылку на изображение
    bot.send_photo(message.chat.id, image_url)
    bot.send_message(message.chat.id, f"{description}\nЦена: {price} ₽")

    inline_clava = types.InlineKeyboardMarkup()
    button1 = types.InlineKeyboardButton(text="Добавить в корзину", callback_data=f"add_to_cart:Кола 🥤:{price}")
    inline_clava.add(button1)
    bot.send_message(message.chat.id, "Чтобы добавить товар нажмите на кнопку", reply_markup=inline_clava)


# Запуск бота
bot.polling()




