# С помощью генератора словарей
# Нужно поменять ключ и значение местами
months = {1: 'January', 2: 'February', 3: 'March', 4: 'April', 5: 'May', 6: 'June', 7: 'July', 8: 'August', 9: 'September', 10: 'October', 11: 'November', 12: 'December'}

result = {month: key for key, month in months.items()}

print(result)

# С помощью генератора словарей вывести словарь 
# Состоящий из позиций чисел в списке numbers, чисел в квадрате
numbers = [-3, 6, 4, 76, 2, -1, 2]
result = {i: numbers[i] ** 2 for i in range(len(numbers))}

print(result)

# Нужно с помощью генератора паролей 
# Вывести словарь ключей и элементов словаря colors
# Кроме значений None
colors = {'a1': 'Blue', 'b2': 'Orange', 'b4': None, 'a6': 'Red', 'c4': None}
result = {key: item for key, item in colors.items() if item != None}

print(result)

# С помощью генератора паролей
# Вывести словарь состоящий из двухзначных чисел
favorite_numbers = {
    'scarlett': 41, 'den': 22, 'viktor': 321, 'lera': 777, 'mahad': 4,
    'manny': 4, 'ken': 8423, 'borya': 12
}
result = {key: digit for key, digit in favorite_numbers.items() if  len(str(digit)) == 2}

print(result)

#
s = '3:animal 4:house 8:tree 2:color 21:moon 31:fire 12:ship'

result = {int(k):v for k, v in [l.split(':') for l in s.split()]}

print(result)

# Нужно вывести словарь в котором ключом выступают числа из numbers
# А значениями - список делителей числа 
numbers = [1, 6, 18]
result = {num: [d for d in range(1, num + 1) if num % d == 0] for num in numbers}

print(result)

# Нужно вывести словарь в котором ключом выступает слово из словаря
# А значениями являются списки кодов ASCII соответсвующих символов этих строк
words = ['yes', 'hello']
result = {word: [ord(char) for char in word] for word in words}

print(result)

# Нужно вывести словарь в котором ключом выступает число не входящее в список remove_keys
# А значениями letter и словаря letters
letters = {4: 'К', 65: 'Щ', 12: 'П', 41: 'М', 36: 'У'}
remove_keys = [12, 65, 14, 37]

result = {key: letter for key, letter in letters.items() if key not in remove_keys}

print(result)

# Нужно вывести словарь в котором ключами выступают имена из словаря студентов
# Значениями у кого рост больше 167 см а вес меньше 75 кг
students = {'Сергей': (165, 62), 'Дима': (178, 61), 'Катя': (162, 62), 'Диана': (168, 69)}
result = {name: val for name, val in students.items() if val[0] > 167 and val[1] < 75}

print(result)

# Нужно вывести словарь где ключом является каждый первый элемент кортежа
# А значениями все остальное
tuples = [(26, 1, 30), (47, 5, 4), (11, 7, 9)]

result = {tuples[i][0]: tuples[i][1:] for i in range(len(tuples))}

print(result)

#
student_ids = ['P042', 'A007', 'A742', 'L331', 'V241']
student_names = [
    'Viktor Karasev', 'Sasha Chernov', 'Liza Odintsova', 'Petr Ulrikh', 'Anna Vasileva'
]
student_grades = [58, 96, 49, 85, 61]

result = [
    {sid: {name: grade}}
    for sid, name, grade in zip(student_ids, student_names, student_grades)
]

print(result)