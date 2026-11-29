from utils import generate_number, check_guess

print("Привет! Добро пожаловать в игру «Угадай число»!")
name = input("Как тебя зовут? ")
print(f"Приятно познакомиться, {name}! Я загадал число от 1 до 100. Попробуй отгадать!")

secret_number = generate_number(1, 100)
attempts = 0

while True:
    guess = int(input("Введи своё число: "))
    attempts += 1

    hint = check_guess(secret_number, guess)
    print(hint)

    if guess == secret_number:
        print(f"Поздравляю, {name}! Ты победил за {attempts} попыток!")
        break
