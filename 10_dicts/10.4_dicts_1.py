# Подается число n затем n строк текста в формате сленговое слово: значние слова
# Затем подается число m и m слов-ключей
# Если слово-ключ есть в словаре вывести значение
# В противном случае вывести Не найдено
n = int(input())
dictionary = {}

for _ in range(n):
    line = input()
    word, meaning = line.split(": ", 1)
    dictionary[word.lower()] = meaning
     
m = int(input())

for _ in range(m):
    query = input().lower()
    if query in dictionary:
        print(dictionary[query])
    else:
        print("Не найдено")

# Проверить являются ли два слова анаграммами
print("YES" if sorted(input()) == sorted(input()) else "NO")

# Нужно проверить являются ли две строки аннаграммами
# В строках могут помимо букв содержаться символы .,!?:;-
a, b = input().lower(), input().lower()

a_letters = "".join(c for c in a if c.isalpha())
b_letters = "".join(c for c in b if c.isalpha())

print("YES" if sorted(a_letters) == sorted(b_letters) else "NO")

# Подается число n затем n строк 2-ух слов синонимов
# Затем подается слово синоним
# Нужно найти синоним к этому слову
# Гарантируется что синоним существует в словаре
n = int(input())
synonyms = {}

for i in range(n):
    w1, w2 = input().split()
    synonyms[w1] = w2
    synonyms[w2] = w1

query = input()
print(synonyms[query])  

# Подается число n затем n строк
# Где первое слово название страны а последующие - города этой страны
# Затем подается число m и m строк с названиями городов
# Нужно вывести в какой стране этот город находится
n = int(input())
res = {}

for _ in range(n):
    text = input().split()
    res[text[0]] = text[1:]
    
m = int(input())

for _ in range(m):
    city = input()
    
    for key in res:
        if city in res[key]:
            print(key)
            
# Подается n строк затем n строк где ключ - имя пользователя
# А значение - его номер(а) телефонов
# Затем подается число m затем m имен
# Нужно вывести все номера пользователей которые были запрошены
n = int(input())
phones = {}

for _ in range(n):
    number, name = input().lower().split()
    phones.setdefault(name, []).append(number)
    
m = int(input())

for _ in range(m):
    name = input().lower()
    
    if name in phones:
        print(*phones[name])
    else:
        print("абонент не найден")
        
# Подается слово в зашифрованном формате 
# Во второй строке подается число n - кол-во букв в словаре
# В следующих n записано -  буква: кол-во повторений
# Нужно расшифровать слово
word = input()
n = int(input())

decoder = {}
for _ in range(n):
    letter, count = input().split(": ")
    decoder[int(count)] = letter
    
for ch in word:
    freq = word.count(ch)
    print(decoder[freq], end="")    
    
# Найти самое редкое слово в строке слов
text = input().lower()

for ch in ".,!?:;-":
    text = text.replace(ch, "")

words = text.split()
res = {}

for word in words:
    res[word] = res.get(word, 0) + 1

min_cnt = min(res.values())

rare_words = [word for word, cnt in res.items() if cnt == min_cnt]

print(min(rare_words))

# Для повторяющихся символов нужно подставить префикс _n
items = input().split()
counts = {}
result = []

for item in items:
    if item not in counts:
        result.append(item)
        counts[item] = 1
    else:
        result.append(f"{item}_{counts[item]}")
        counts[item] += 1

print(" ".join(result))
     
# Подается кол-во машин которые приехали на парковке
# В формате ID машины: время пребытия на парковку
# Если машина простояла на парковке меньше 2-ух часов
# То плата не взимается
# Если простоит больше двух то стоимость считается по тарифу 3 рубля/мин
n = int(input())
arrivals = {}

for _ in range(n):
    car_id, t = input().split(": ")
    parts = t.split(":")
    arrivals[car_id] = int(parts[0]) * 60 + int(parts[1])
    
m = int(input())
durations = {}

for _ in range(m):
    car_id, t_leave = input().split(": ")
    parts = t_leave.split(":")
    durations[car_id] = int(parts[0]) * 60 + int(parts[1])
    
for car_id in durations:
    if car_id in arrivals:
        arrive_time = arrivals[car_id]
        leave_time = durations[car_id]
            
        if leave_time < arrive_time:
            leave_time += 24 * 60

        parked = leave_time - arrive_time

        if parked > 120:
            cost_parking = (parked - 120) * 3
            print(f"{car_id}: {cost_parking}₽")
        else:
            print(f"{car_id}: оплата не взимается")                                     
            
    