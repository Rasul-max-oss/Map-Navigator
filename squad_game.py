import random
import time


def red_light_green_light():
    print("\n=== Красный свет, зеленый свет ===")
    print("Добеги до финиша, но остановись, когда я скажу 'Красный свет'!")
    input("Нажми Enter, чтобы начать...")

    distance = 0
    while distance < 10:
        time.sleep(1)
        if random.choice(["зеленый", "красный"]) == "красный":
            print("\nКрасный свет! Стой!")
            action = input("Бежишь (б) или стоишь (с)? ").lower()
            if action == "б":
                print("Ты проиграл! Ты двигался на красный свет.")
                return False
            else:
                print("Молодец, ты остановился!")
        else:
            print("\nЗеленый свет! Беги!")
            distance += 1
            print(f"Ты пробежал {distance} метров.")

    print("Ты дошел до финиша! Победа!")
    return True


def honeycomb():
    print("\n=== Сахарные соты ===")
    print("Вырежи фигуру, не сломав её!")
    shapes = ["треугольник", "круг", "звезда"]
    shape = random.choice(shapes)
    print(f"Твоя фигура: {shape}")

    attempts = 3
    while attempts > 0:
        cut = input("Что ты вырезаешь? ").lower()
        if cut == shape:
            print("Ты справился! Фигура цела.")
            return True
        else:
            attempts -= 1
            print(f"Ошибка! Осталось попыток: {attempts}")

    print("Ты сломал фигуру! Проигрыш.")
    return False


def tug_of_war():
    print("\n=== Перетягивание каната ===")
    print("Выбери стратегию: тянуть сильно (т) или слабо (с).")
    strategy = input("Твоя стратегия: ").lower()

    opponent_strategy = random.choice(["т", "с"])
    if strategy == opponent_strategy:
        print("Ничья! Переигрываем...")
        return tug_of_war()
    elif (strategy == "т" and opponent_strategy == "с") or (strategy == "с" and opponent_strategy == "т"):
        print("Ты выиграл! Противник проиграл.")
        return True
    else:
        print("Ты проиграл! Противник оказался сильнее.")
        return False


def glass_bridge():
    print("\n=== Стеклянный мост ===")
    print("Выбери правильную плитку: левая (л) или правая (п).")
    steps = 5
    correct_steps = 0

    while steps > 0:
        choice = input("Твой выбор (л/п): ").lower()
        if random.choice(["л", "п"]) == choice:
            print("Правильно! Иди дальше.")
            correct_steps += 1
        else:
            print("Ошибка! Ты упал.")
            return False
        steps -= 1

    if correct_steps == 5:
        print("Ты прошел мост! Победа!")
        return True


def squid_game():
    print("Добро пожаловать в Игру в Кальмара!")
    print("Ты должен пройти несколько испытаний, чтобы выиграть.")

    if not red_light_green_light():
        print("Ты выбыл из игры.")
        return

    if not honeycomb():
        print("Ты выбыл из игры.")
        return

    if not tug_of_war():
        print("Ты выбыл из игры.")
        return

    if not glass_bridge():
        print("Ты выбыл из игры.")
        return

    print("\nПоздравляю! Ты прошел все испытания и выиграл Игру в Кальмара!")


# Запуск игры
squid_game()