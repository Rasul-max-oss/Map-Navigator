import telebot
import requests

# Замените 'YOUR_BOT_TOKEN' на токен вашего бота
bot = telebot.TeleBot('7404655727:AAHIZ69k4wDH992NYqoBq9WnT2lV1mWOdv8')

# Список API бирж для получения курсов различных криптовалют
EXCHANGES = [
    {
        "name": "Binance",
        "url": "https://api.binance.com/api/v3/ticker/price?symbol={pair}",
        "key": "price",  # Ключ для извлечения цены
        "pairs": {
            "BTC": "BTCUSDT",
            "ETH": "ETHUSDT",
            "LTC": "LTCUSDT",
            "XRP": "XRPUSDT",
            "ADA": "ADAUSDT"
        }
    },
    {
        "name": "OKX",
        "url": "https://www.okx.com/api/v5/market/ticker?instId={pair}",
        "key": "data.0.last",  # Ключ для извлечения цены
        "pairs": {
            "BTC": "BTC-USDT",
            "ETH": "ETH-USDT",
            "LTC": "LTC-USDT",
            "XRP": "XRP-USDT",
            "ADA": "ADA-USDT"
        }
    },
    {
        "name": "Bybit",
        "url": "https://api.bybit.com/v2/public/tickers?symbol={pair}",
        "key": "result.0.last_price",  # Ключ для извлечения цены
        "pairs": {
            "BTC": "BTCUSDT",
            "ETH": "ETHUSDT",
            "LTC": "LTCUSDT",
            "XRP": "XRPUSDT",
            "ADA": "ADAUSDT"
        }
    },
    {
        "name": "Kraken",
        "url": "https://api.kraken.com/0/public/Ticker?pair={pair}",
        "key": "result.{pair}.c.0",  # Ключ для извлечения цены
        "pairs": {
            "BTC": "XBTUSDT",
            "ETH": "ETHUSDT",
            "LTC": "LTCUSDT",
            "XRP": "XRPUSDT",
            "ADA": "ADAUSDT"
        }
    },
    {
        "name": "Huobi",
        "url": "https://api.huobi.pro/market/detail/merged?symbol={pair}",
        "key": "tick.close",  # Ключ для извлечения цены
        "pairs": {
            "BTC": "btcusdt",
            "ETH": "ethusdt",
            "LTC": "ltcusdt",
            "XRP": "xrpusdt",
            "ADA": "adausdt"
        }
    },
    {
        "name": "Gate.io",
        "url": "https://api.gateio.ws/api/v4/spot/tickers?currency_pair={pair}",
        "key": "0.last",  # Ключ для извлечения цены
        "pairs": {
            "BTC": "BTC_USDT",
            "ETH": "ETH_USDT",
            "LTC": "LTC_USDT",
            "XRP": "XRP_USDT",
            "ADA": "ADA_USDT"
        }
    },
    {
        "name": "KuCoin",
        "url": "https://api.kucoin.com/api/v1/market/orderbook/level1?symbol={pair}",
        "key": "data.price",  # Ключ для извлечения цены
        "pairs": {
            "BTC": "BTC-USDT",
            "ETH": "ETH-USDT",
            "LTC": "LTC-USDT",
            "XRP": "XRP-USDT",
            "ADA": "ADA-USDT"
        }
    }
]

# Функция для получения данных о топ-10 биржах (CoinGecko API)
def get_exchange_info():
    url = "https://api.coingecko.com/api/v3/exchanges"
    response = requests.get(url)
    if response.status_code == 200:
        return response.json()
    else:
        return None

# Функция для получения текущего курса криптовалюты для конкретной биржи
def get_exchange_price(api, coin="BTC"):
    try:
        # Получаем торговую пару для указанной криптовалюты
        pair = api["pairs"].get(coin)
        if not pair:
            return None  # Если пара не найдена

        # Формируем URL с подставленной парой
        url = api["url"].format(pair=pair)
        response = requests.get(url)
        if response.status_code == 200:
            data = response.json()

            # Извлекаем цену в зависимости от API
            if api["name"] == "Binance":
                price = data[api["key"]]
            elif api["name"] == "OKX":
                keys = api["key"].split('.')
                price = data
                for key in keys:
                    if key.isdigit():
                        key = int(key)
                    price = price[key]
            elif api["name"] == "Bybit":
                price = data[api["key"]]
            elif api["name"] == "Kraken":
                # Для Kraken ключ выглядит как result.{pair}.c.0
                keys = api["key"].format(pair=pair).split('.')
                price = data
                for key in keys:
                    if key.isdigit():
                        key = int(key)
                    price = price[key]
            elif api["name"] == "Huobi":
                keys = api["key"].split('.')
                price = data
                for key in keys:
                    if key.isdigit():
                        key = int(key)
                    price = price[key]
            elif api["name"] == "Gate.io":
                keys = api["key"].split('.')
                price = data
                for key in keys:
                    if key.isdigit():
                        key = int(key)
                    price = price[key]
            elif api["name"] == "KuCoin":
                keys = api["key"].split('.')
                price = data
                for key in keys:
                    if key.isdigit():
                        key = int(key)
                    price = price[key]
            return float(price)  # Возвращаем цену как число
    except Exception as e:
        print(f"Ошибка при запросе к {api['name']}: {e}")
    return None  # Если не удалось получить цену

# Функция для получения P2P-предложений (Binance P2P)
def get_binance_p2p_offers(coin="BTC", fiat="RUB", trade_type="BUY", payment_method="Tinkoff"):
    url = "https://p2p.binance.com/bapi/c2c/v2/friendly/c2c/adv/search"
    payload = {
        "page": 1,
        "rows": 10,  # Количество предложений
        "asset": coin,  # Криптовалюта (например, BTC)
        "fiat": fiat,  # Фиатная валюта (например, RUB)
        "tradeType": trade_type,  # Тип сделки: BUY или SELL
        "payTypes": [payment_method]  # Платежный метод (например, Tinkoff)
    }
    response = requests.post(url, json=payload)
    if response.status_code == 200:
        return response.json()
    return None

# Функция для парсинга P2P-предложений
def parse_p2p_offers(offers):
    if not offers or "data" not in offers or not offers["data"]:
        return None  # Если данные пустые или отсутствуют

    best_offer = min(offers["data"], key=lambda x: float(x["adv"]["price"]))
    return {
        "price": float(best_offer["adv"]["price"]),
        "fiat": best_offer["adv"]["fiatUnit"],
        "asset": best_offer["adv"]["asset"],
        "payment_method": best_offer["adv"]["payTypes"][0]
    }

# Обработчик команды /start
@bot.message_handler(commands=['start'])
def send_welcome(message):
    bot.reply_to(message, "Привет! Я бот, который предоставляет информацию о биржах и курсах криптовалют. Используй команду /exchanges чтобы получить список топ-10 бирж или /price <криптовалюта> чтобы узнать текущий курс (например, /price BTC).")

# Обработчик команды /exchanges
@bot.message_handler(commands=['exchanges'])
def send_exchanges(message):
    exchanges = get_exchange_info()
    if exchanges:
        response = "Топ-10 бирж:\n"
        for exchange in exchanges[:10]:  # Покажем топ-10 бирж
            response += f"• {exchange['name']} - {exchange['url']}\n"
        bot.reply_to(message, response)
    else:
        bot.reply_to(message, "❌ Не удалось получить данные о биржах.")

# Обработчик команды /price
@bot.message_handler(commands=['price'])
def show_price(message):
    prices = []
    # Получаем аргумент команды (например, /price BTC)
    command_parts = message.text.split()
    if len(command_parts) > 1:
        coin = command_parts[1].upper()  # Например, BTC, ETH, LTC
    else:
        coin = "BTC"  # По умолчанию BTC

    response = f"Текущий курс {coin}/USDT:\n"
    for exchange in EXCHANGES:
        price = get_exchange_price(exchange, coin)
        if price:
            response += f"• {exchange['name']}: {round(price, 2)} $\n"
            prices.append(price)
        else:
            response += f"• {exchange['name']}: Не удалось получить данные\n"

    # Добавляем P2P-предложения
    p2p_offers = get_binance_p2p_offers(coin=coin, fiat="RUB", trade_type="BUY", payment_method="Tinkoff")
    if p2p_offers:
        p2p_data = parse_p2p_offers(p2p_offers)
        if p2p_data:  # Проверяем, что данные не пустые
            response += f"\nP2P-предложение (Binance):\n" \
                        f"• Цена: {p2p_data['price']} {p2p_data['fiat']}\n" \
                        f"• Платежный метод: {p2p_data['payment_method']}\n"
            prices.append(p2p_data["price"])
        else:
            response += "\nP2P-предложения не найдены.\n"

    bot.reply_to(message, response)

    if prices:
        max_price = max(prices)
        min_price = min(prices)
        difference = max_price - min_price

        send_message = f"Самая высокая цена: {max_price} $\n" \
                       f"Самая низкая цена: {min_price} $\n" \
                       f"Разница между ними: {difference} $"

        # Проверка порога для арбитража
        ARBITRAGE_THRESHOLD = 10  # Порог в долларах
        if difference > ARBITRAGE_THRESHOLD:
            send_message += f"\n🚀 Возможность арбитража! Разница превышает {ARBITRAGE_THRESHOLD} $."

        bot.send_message(message.chat.id, send_message)

# Запуск бота
bot.polling()