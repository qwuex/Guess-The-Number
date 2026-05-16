import random

def set_difficulty():
    print("Выберите уровень сложности:")
    print("1 — Легкий (числа 1-10, 5 попыток)")
    print("2 — Средний (числа 1-50, 7 попыток)")
    print("3 — Сложный (числа 1-100, 9 попыток)")
    
    choice = input("Введите номер уровня: ")
    
    if choice == "1":
        return 10, 5
    if choice == "2":
        return 50, 7
    if choice == "3":
        return 100, 9
    else:
        print("Неверный ввод. Автоматически выбран сложный уровень.")
        return 100, 10

def play_game():
    max_number, attempts = set_difficulty()
    secret_number = random.randint(1, max_number)
    
    print(f"\nЯ загадал число от 1 до {max_number}. У вас есть {attempts} попыток.")
    
    for attempt in range(1, attempts + 1):
        try:
            guess = int(input(f"Попытка {attempt}. Ваш вариант: "))
        except ValueError:
            print("Пожалуйста, введите целое число.")
            continue
            
        if guess == secret_number:
            print(f"Поздравляю! Вы угадали число за {attempt} попыток!")
            return
        elif guess < secret_number:
            print("Загаданное число больше.")
        else:
            print("Загаданное число меньше.")
            
    print(f"\nПопытки закончились. Вы проиграли! Было загадано число {secret_number}.")

play_game()
