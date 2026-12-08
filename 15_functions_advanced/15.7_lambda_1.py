"""
15.7 Анонимные функции (lambda). Часть 1

Lambda-функции позволяют создавать короткие однострочные функции "на лету".
Они полезны, когда нужно передать простую функцию в функции высшего порядка
(map, filter, reduce, sorted), не объявляя отдельный def-блок.
"""


# 1. Использование lambda с map, filter и reduce
# Задача:
# 1. Используя map и lambda, возвести в квадрат каждый элемент списка floats 
#    и округлить результат до 1 знака после запятой.
# 2. Используя filter и lambda, оставить в списке words только те слова, 
#    длина которых больше 4 символов и которые являются палиндромами 
#    (читаются одинаково слева направо и справа налево).
# 3. Используя reduce и lambda, вычислить произведение всех чисел из списка numbers.

from functools import reduce

floats = [2.3, 3.1, 4.5, 5.0]
words = ['level', 'test', 'madam', 'hi', 'racecar']
numbers = [1, 2, 3, 4, 5]

# Map: квадрат числа, округленный до 1 знака
map_result = list(map(lambda num: round(num ** 2, 1), floats))

# Filter: длина > 4 И слово равно своему реверсу
filter_result = list(filter(lambda word: len(word) > 4 and word == word[::-1], words))

# Reduce: перемножение всех элементов, начальное значение 1
reduce_result = reduce(lambda x, y: x * y, numbers, 1)

print(map_result)
print(filter_result)
print(reduce_result)


# 2. Фильтрация и сортировка данных о городах
# Задача: Дан список кортежей с данными о городах: (Имя города, Население, Статус).
# Нужно найти города-миллионеры (население > 10 000 000), 
# которые являются столицами (статус == "primary"), 
# отсортировать их по убыванию населения и вывести список имен.

data = [
    ("Москва", 12500000, "primary"),
    ("Санкт-Петербург", 5300000, "secondary"),
    ("Пекин", 21500000, "primary"),
    ("Токио", 13900000, "primary"),
    ("Нью-Йорк", 8000000, "secondary")
]

# Фильтруем: население > 10 млн И статус "primary"
# Сортируем полученный список по второму элементу кортежа (население) по убыванию
sorted_cities = sorted(filter(lambda city: city[1] > 10000000 and city[2] == "primary", data))

city_names = list(map(lambda city: city[0], sorted_cities))

print(f"Cities: {', '.join(city_names)}")