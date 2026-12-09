"""
15.8 Анонимные функции. Часть 2

В этом разделе рассматриваются более сложные примеры использования lambda-функций:
- Вложенные проверки и работа со строками.
- Валидация числовых строк.
- Сложная фильтрация и преобразование данных.
- Работа со смешанными типами данных.
- Вычисление многочленов.
"""


# 1. Проверка на делимость
# Задача: Создать lambda-функцию, которая возвращает True, если число делится на 19 или на 13 без остатка.

func = lambda x: x % 19 == 0 or x % 13 == 0


# 2. Проверка строк (начинается и заканчивается на 'a')
# Задача: Фильтровать список строк, оставляя только те, которые (без учета регистра)
# начинаются на 'a' и заканчиваются на 'a'.

words = ['apple', 'banana', 'avocado', 'ant', 'a', 'test']
func = lambda s: s.lower().startswith('a') and s.lower().endswith('a')
filtered_words = list(filter(func, words))


# 3. Валидация строки на число
# Задача: Проверить, является ли строка допустимым представлением числа (целого или дробного).
# Учитываются возможные минусы и десятичные точки.

numbers_str = ['123', '-45.6', '1.2.3', '-1.2.3', 'abc', '  10  ']
is_num = lambda s: s.strip('-').replace('.', '').isdigit() and s.count(".") <= 1 and s.count("-") <= 1 and "-" not in s[1:]
valid_numbers = list(filter(is_num, numbers_str))


# 4. Фильтрация слов по длине
# Задача: Оставить в списке только слова длиной 6 символов и отсортировать их алфавитно.

words = ['python', 'java', 'javascript', 'c', 'go', 'kotlin', 'rust']
res = sorted(filter(lambda word: len(word) == 6, words))
print(*res)


# 5. Сложная фильтрация и трансформация чисел
# Задача: Оставить в списке числа, которые четные ИЛИ (нечетные и <= 47).
# Четные числа разделить на 2, нечетные оставить как есть.

numbers = [10, 25, 48, 50, 1, 47, 100]
res = list(filter(lambda num: num % 2 == 0 or num % 2 == 1 and num <= 47, numbers))
# Генератор для трансформации: если четное -> // 2, иначе -> как есть
print(*(digit // 2 if digit % 2 == 0 else digit for digit in res))


# 6. Сортировка городов по последнему символу штата
# Задача: Дан список кортежей (население, штат). Отсортировать по последней букве названия штата (по убыванию).

data = [
    (19542209, 'New York'), (4887871, 'Alabama'),
    (1420491, 'Hawaii'), (626299, 'Vermont'),
    (1805832, 'West Virginia'), (39865590, 'California'),
]
res = sorted(data, key=lambda stadt: stadt[1][-1], reverse=True)
for population, state in res:
    print(f"{state}: {population}")


# 7. Сортировка по длине, затем по алфавиту
# Задача: Отсортировать список слов сначала по длине, а при равной длине — алфавитно.

data = ['banana', 'pie', 'apple', 'honeydew', 'kiwi']
res = sorted(data, key=lambda x: (len(x), x))
print(*res)


# 8. Поиск максимума среди целых чисел
# Задача: Дан смешанный список. Найти максимальное целое число.

mixed_list = [1, 'a', 5, 10, 'b', 3]
res = max([x for x in mixed_list if isinstance(x, int)])
print(res)


# 9. Разделение и сортировка смешанного списка
# Задача: Разделить смешанный список на числа и строки. Отсортировать числа по возрастанию,
# строки по убыванию. Вывести сначала числа, затем строки.

mixed_list = [10, 'zebra', 2, 'apple', 1, 'banana']
numbers = sorted([digit for digit in mixed_list if isinstance(digit, int)])
letters = sorted([letter for letter in mixed_list if isinstance(letter, str)])
print(*numbers, end=" ")
print(*letters)


# 10. Инверсия цветов RGB
# Задача: Заданы R, G, B. Вывести инвертированные значения (255 - color).

r, g, b = map(int, input().split())
print(255 - r, 255 - g, 255 - b)


# 11. Вычисление значения многочлена
# Задача: Дан список коэффициентов (от старшего к младшему) и значение x.
# Вычислить значение многочлена, используя map и reduce.

from functools import reduce

def evaluate(coefficients, x):
    # Вычисляем значение каждого члена многочлена: aᵢ * xⁱ
    # range генерирует степени от len-1 до 0
    terms = map(lambda coeff, power: coeff * (x ** power), 
                coefficients, 
                range(len(coefficients) - 1, -1, -1))
    # Складываем все члены многочлена
    result = reduce(lambda a, b: a + b, terms)
    return result

# Чтение входных данных (коэффициенты и x)
# Пример: 1 2 3 (x^2 + 2x + 3) при x=2
coefficients = list(map(int, input().split()))
x = int(input())

# Вычисление и вывод результата
print(evaluate(coefficients, x))