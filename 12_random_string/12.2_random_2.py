# Написать функцию которая выводит случайный корректный ip адрес
import random 

def generate_ip_address():
    res = [str(random.randint(0, 255)) for _ in range(4)]
        
    return ".".join(res)

# Написать функцию которая создает анагамму на основе word и выводит как строку
import random

def get_anagram(word):
    word = list(word)
    random.shuffle(word)
    
    return "".join(word)

# Написать функцию Бинго 5 * 5 карточка с числами от 1 до 75 (включительно)
import random

def generate_bingo():
    nums = random.sample(range(1, 76), 25)
    matrix = [nums[i : i + 5] for i in range(0, 25, 5)]
    matrix[2][2] = 0
    
    return matrix

# Написать функцию которая генерирует случайный Латверский почтовый индекс
import random

def generate_index():
    letters = [random.choice("ABCDEFGHIJKLMNOPQRSTUVWXYZ") for _ in range(4)]
    n1 = random.randint(0, 99)
    n2 = random.randint(0, 99)
    return f"{letters[0]}{letters[1]}{n1}_{n2}{letters[2]}{letters[3]}"

# Тайный друг
import random

def get_secret_friend(students):
    res = {}
    students = list(students)
    random.shuffle(students)
    
    for i in range(len(students)):
        res[str(students[i])] = str(students[i - 1])
    
    return res
        
# Написать функцию которая генерирует n паролей длинной m символов
import random
import string

def generate_password(count, length):
    symbols = [item for item in (string.ascii_letters + string.digits) if item not in 'lI1oO0']
    password = [random.choice(symbols) for _ in range(length)]
    
    return "".join(password)

count = int(input())
length = int(input())

for _ in range(count):
    print(generate_password(count, length)) 
    
# Написать функцию которая генерирует n паролей длинной m символов
# В пароле должна быть как минимум одна буква нижнего и верхнего регистра
# И как минимум одна цифра
import random
import string

def generate_password(length):
    lower = [c for c in string.ascii_lowercase if c not in 'lo']
    upper = [c for c in string.ascii_uppercase if c not in 'IO']
    digits = [c for c in string.digits if c not in '10']
    symbols = lower + upper + digits
    
    password = [
        random.choice(lower),
        random.choice(upper),
        random.choice(digits),
    ]

    password += [random.choice(symbols) for _ in range(length - 3)]

    random.shuffle(password)
    
    return "".join(password)

count = int(input())
length = int(input())

for _ in range(count):
    print(generate_password(length))     
        
    