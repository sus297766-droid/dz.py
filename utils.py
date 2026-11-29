import random

def generate_number(start, end):
    return random.randint(start, end)

def check_guess(secret, guess):
    if guess < secret:
        return "Загаданное число больше!"
    elif guess > secret:
        return "Загаданное число меньше!"
    else:
        return "В яблочко!"
