# Нужно вывести словарь в котором значения в списке меньше 21
my_dict = {
    'math_grades': [10, 7, 36, 14, 25], 'physics_grades': [14, 28, 7, 10, 36, 5],
    'chemistry_grades': [10, 14, 19, 20, 21], 'geography_grades': [10, 15, 19, 34],
}
my_dict = {key: [digit for digit in val if digit < 21] for key, val in my_dict.items()}
print(my_dict)

# Вывести email в формате почта@имя
emails = {
    'gmail.com': ['johnny', 'monkey-man'],
    'hotmail.com': ['chani'],
    'yandex.ru': ['petrpn', 'rtgxv5dsfsd4'],
}

res = []

for email, names in emails.items():
    for name in names:
        res.append(name + "@" + email)

print(*sorted(res), sep="\n")

# Нужно для каждого слова из списка 
# Вывести порядковый номер вхождения слова в строку
words = input().split()

counts = {}
for word in words:
    count = counts.get(word, 0) + 1
    counts[word] = count
    print(count, end=' ')
    
# ДНК на РНК поменять      
dnk_to_rnk = {"G":"C", "C":"G","T":"A","A":"U"}
text = input().upper()

for ch in text:
    print(dnk_to_rnk[ch], end="")
    
# Посчитать стоимость слова по ценам из словаря
d = {
    1: "AEILNORSTU",
    2: "DG",
    3: "BCMP",
    4: "FHVWY",
    5: "K",
    8: "JX",
    10: "QZ"
}

word = input()
total = 0

for ch in word:
    for cost, letters in d.items():
        if ch in letters:
            total += cost
            
print(total)   

# URL адрес
def build_query_string(params):
    parts = [f"{key}={param}" for key, param in sorted(params.items())]
    
    return "&".join(parts)

#
n = int(input())
commands = {'write': 'W', 'read': 'R','execute': 'X'}
files = {}
    
for _ in range(n):
    text = input().split()
    files[text[0]] = text[1:]
    
m = int(input())

for _ in range(m):
    text = input().split()
    
    if commands[text[0]] in files[text[1]]:
        print("OK")
    else:
        print("Access denied")

# Написать функцию слияния словарей
# Функция принимает список словарей values
# Каждый ключ которого содержит множество
def merge(values):
    result = {}
    
    for d in values:
        for key, value in d.items():
            if key not in result:
                result[key] = set()
            result[key].add(value)
        
    return result

# На вход подается число n затем n строк
# В формате покупатель товар количество
# Нужно вывести список всех покупаетелй с их товарами
n = int(input())
users = {}

for _ in range(n):
    name, item, count = input().split()
    count = int(count)
    
    if name not in users:
        users[name] = {}
    
    users[name][item] = users[name].get(item, 0) + count

for name in sorted(users):
    print(f"{name}:")
    
    for item in sorted(users[name]):
        print(f"{item} {users[name][item]}")
    
             
        