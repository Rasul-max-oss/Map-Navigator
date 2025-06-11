import json
import random
import telebot
from telebot import types


TOKEN  = 'TOKEN'


# Имя фаила для хранения корзины
CART_FILE = 'cart.json'


# Загрузка корзины из фаилы
def load_cart():
   try:
       with open(CART_FILE, 'r') as f:
           return json.load(f)
   except FileNotFoundError:
       return {}


# Сохронение корзины в файл
def save_cart(cart):
   with open(CART_FILE, 'w') as f:
       json.dump(cart, f, indent=4)
# Очистка корзины
def clear_cart(user_id, cart):
   if str(user_id) in cart:
       del cart[str(user_id)]
       save_cart(cart)


#  Получить корзину пользователя
def get_user_cart(user_id, cart):
   return cart.get(str(user_id), {})


# Функция добавления товара в корзину
def add_to_cart(user_id, product_name, price, quantity=1):


# Загружаем текущую корзину из файла
   cart = load_cart()


# Преобразуем user_id в строку, потому что JSON требует строки как клбчи
   user_id_str = str(user_id)


# Если пользователя ещё нет в корзине ---- создаём для него пустую корзину
   if user_id_str not in cart:
       cart[user_id_str] = {}
# Получаем корзину конкретного пользователя
   user_cart = cart[user_id_str]
# Если такой товар уже есть в корзине увеличиваем количество
   if product_name in user_cart:
       user_cart[product_name]['quantity'] += quantity
   else:
       # Иначе добовляем товар в корзину с указаной ценой и колтчеством
       user_cart[product_name] = {'price': price, 'quantity': quantity}


   # Сохраняем обновлёееую корзину обратно в файл
   save_cart(cart)






# vyrabime objek robota
bot = telebot.TeleBot(TOKEN)


@bot.message_handler(func=lambda message: message.text == "🧹 Очистить корзину")
def hendle_clear_cart(message):
   cart = load_cart()
   user_id = message.from_user.id


   if not isinstance(cart, dict):
       bot.send_message(message.chat.id,"Ошибка: Корзина недоступна." )
       return
   clear_cart(user_id, cart)


   markup = types.ReplyKeyboardMarkup(resize_keyboard=True)
   btn_catalog = types.KeyboardButton("🍫 Catalog")
   btn_cart = types.KeyboardButton("🛒 Cart")
   btn_help = types.KeyboardButton("❓ Help")
   markup.add(btn_catalog, btn_cart, btn_help)


   bot.send_message(message.chat.id, "✅ Ваша корзина успешно очищена!", reply_markup=markup)






@bot.message_handler(commands=['start'])
def send_welcome(message):
   markup = types.ReplyKeyboardMarkup(resize_keyboard=True)
   btn_catalog = types.KeyboardButton("🍫 Catalog")
   btn_cart = types.KeyboardButton("🛒 Cart")
   btn_help = types.KeyboardButton("❓ Help")
   markup.add(btn_catalog,btn_cart,btn_help)
   bot.reply_to(message, "Welcome to candy's world 🥰")
   bot.send_message(message.chat.id, "Снизу кнопки для выбора 🍭", reply_markup=markup)


@bot.message_handler(func=lambda message: message.text == "🍫 Catalog")
def send_menu(message):
   markup = types.ReplyKeyboardMarkup(resize_keyboard=True)
   btn_choco = types.KeyboardButton("🍫 Milka")
   btn_caramel = types.KeyboardButton("🍭 Caramel")
   btn_ice = types.KeyboardButton("🍦 Ice-cream")
   btn_chips = types.KeyboardButton("🍥 Chips")
   btn_tea = types.KeyboardButton("🥤 Bubble-tea")
   btn_back = types.KeyboardButton("Back!!!!!!!")
   markup.add(btn_tea,btn_ice,btn_chips,btn_caramel,btn_choco,btn_back)
   bot.send_message(message.chat.id, "Выберите взкусняшку 😋", reply_markup=markup)




@bot.message_handler(func=lambda message: message.text == "🍫 Milka")
def send_Milk(message):
   url= "https://pi.nice-cdn.com/upload/image/product/large/default/milka-whole-hazelnuts-chocolate-100-g-1188920-cs.png"
   bot.send_photo(message.chat.id, url, "Milka")
   markup = types.InlineKeyboardMarkup()
   btn_order = types.InlineKeyboardButton("Добавить в корзину", callback_data="order_milka")
   markup.add(btn_order)
   bot.send_message(message.chat.id, "🍫 Milka - 45 Kč.\nМолочный шоколад с нежным вкусом орехов", reply_markup=markup)


@bot.callback_query_handler(func=lambda call: call.data == "order_milka")
def handle_order_milka(call):
   add_to_cart(call.from_user.id, "Milka",45)
   bot.send_message(call.message.chat.id, "Вы добавили Milka в корзину")


# Показать корзину
@bot.message_handler(func=lambda message: message.text == "🛒 Cart")
def show_cart(message):
   cart = load_cart()
   user_cart = get_user_cart(message.from_user.id, cart)
   if not user_cart:
       bot.send_message(message.chat.id, "Ваша корзина пуста.")
       return
   total = 0


   response = "Ввшв корзина:\n"
   for product, info in user_cart.items():
       item_total = info['price'] * info['quantity']
       total += item_total
       response += f"{product} x{info['quantity']} = {item_total} Kč\n"
   response += f"\n💰 Общая сумма: {total} Kč"


   markup = types.ReplyKeyboardMarkup(resize_keyboard=True)
   btn_clear = types.KeyboardButton("🧹 Очистить корзину")
   btn_back = types.KeyboardButton("Back!!!!!!!")
   markup.add(btn_clear, btn_back)


   bot.send_message(message.chat.id, response, reply_markup=markup)


@bot.message_handler(func=lambda message: message.text == "🍭 Caramel")
def send_Caramel(message):
   url= "https://www.whitakerschocolates.com/cdn/shop/articles/Who-Invented-Caramel_720x720.jpg?v=1715958777"
   bot.send_photo(message.chat.id, url, "Caramel")
   markup = types.InlineKeyboardMarkup()
   btn_order = types.InlineKeyboardButton("Добавить в корзину", callback_data="order_caramel")
   markup.add(btn_order)
   bot.send_message(message.chat.id, "🍭 Caramel - 20 Kč.\nКаромаль нуууу что сказать только каромель из сахора", reply_markup=markup)




@bot.callback_query_handler(func=lambda call: call.data == "order_caramel")
def handle_order_caramel(call):
   add_to_cart(call.from_user.id, "Caramel",20)
   bot.send_message(call.message.chat.id, "Вы добавили Caramel в корзину")




@bot.message_handler(func=lambda message: message.text == "🍦 Ice-cream")
def send_Ice(message):
   url= "https://cdn.loveandlemons.com/wp-content/uploads/2023/06/homemade-ice-cream.jpg"
   bot.send_photo(message.chat.id, url, "Ice")
   markup = types.InlineKeyboardMarkup()
   btn_order = types.InlineKeyboardButton("Добавить в корзину", callback_data="order_ice")
   markup.add(btn_order)
   bot.send_message(message.chat.id, "🍦 Ice-cream - 60 Kč\nНатуральное морожоное", reply_markup=markup)




@bot.callback_query_handler(func=lambda call: call.data == "order_ice")
def handle_order_ice(call):
   add_to_cart(call.from_user.id, "Ice-cream",60)
   bot.send_message(call.message.chat.id, "Вы добавили Ice-cream в корзину")




@bot.message_handler(func=lambda message: message.text == "🍥 Chips")
def send_Chips(message):
   url= "https://cdn.myshoptet.com/usr/www.luxusnicokolady.cz/user/shop/big/13309-1_0006-viva-crunchy-chips-bbq.png?65d5eccf"
   bot.send_photo(message.chat.id, url, "Chips")
   markup = types.InlineKeyboardMarkup()
   btn_order = types.InlineKeyboardButton("Добавить в 🍥 корзину", callback_data="order_chips")
   markup.add(btn_order)
   bot.send_message(message.chat.id, "🍥 Chips - 68 Kč.\nХимия но дети это любят", reply_markup=markup)


@bot.callback_query_handler(func=lambda call: call.data == "order_chips")
def handle_order_chips(call):
   add_to_cart(call.from_user.id, "Chips",68)
   bot.send_message(call.message.chat.id, "Вы добавили Chips в корзину")






@bot.message_handler(func=lambda message: message.text == "🥤 Bubble-tea")


def send_Tea(message):
   url= "https://entirelyelizabeth.com/wp-content/uploads/2022/12/IMG_1914-2.jpg"
   bot.send_photo(message.chat.id, url, "Tea")
   markup = types.InlineKeyboardMarkup()
   btn_order = types.InlineKeyboardButton("Добавить в корзину", callback_data="order_tea")
   markup.add(btn_order)
   bot.send_message(message.chat.id, "🥤 Bubble-tea - 100 Kč.\nСладкое и вкусное но многовато сахара", reply_markup=markup)


@bot.callback_query_handler(func=lambda call: call.data == "order_tea")
def handle_order_tea(call):
   add_to_cart(call.from_user.id, "Bubble-tea",100)
   bot.send_message(call.message.chat.id, "Вы добавили Bubble-tea 🥤 в корзину")


@bot.message_handler(func=lambda message: message.text == "Back!!!!!!!")
def send_Back(message):
   markup = types.ReplyKeyboardMarkup(resize_keyboard=True)
   btn_catalog = types.KeyboardButton("🍫 Catalog")
   btn_cart = types.KeyboardButton("🛒 Cart")
   btn_help = types.KeyboardButton("❓ Help")
   markup.add(btn_catalog, btn_cart, btn_help)
   bot.send_message(message.chat.id, "Снизу кнопки для выбора 🍭", reply_markup=markup)




@bot.message_handler(func=lambda message: message.text == "❓ Help")
def send_Help(message):
   markup = types.ReplyKeyboardMarkup(resize_keyboard=True)
   btn_catalog = types.KeyboardButton("🍫 Catalog")
   btn_cart = types.KeyboardButton("🛒 Cart")
   btn_help = types.KeyboardButton("❓ Help")
   markup.add(btn_catalog, btn_cart, btn_help)
   bot.send_message(message.chat.id, "Здесь можешь купить што хочешь!", reply_markup=markup)



bot.polling()

