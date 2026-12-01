# Написать функцию random которая имитирует подбрасывание монеты
import random

def coin_flip():
    coin = ["Орел", "Решка"]
    return random.choice(coin)
    
# Написать функцию которая имитирует бросание игрального кубика
# Нужно вывести число от 1 до 6 включительно
import random

def dice_flip():
    return random.randint(1, 6)

# Написать функцию генератора случайного пароля с аргументом длины пароля
import random 

def generate_password(length):
    chars = 'abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ'
    password = ""
    
    for _ in range(length):
        password += random.choice(chars)
        
    return password    

# Написать функцию которая выводит 7 случайных чисел в диапозоне от 1 до 49 (включ.)
import random

def generate_lottery_ticket():
    numbers = random.sample(range(1, 50), 7)
    
    numbers.sort()
    
    return " ".join([str(num) for num in numbers])