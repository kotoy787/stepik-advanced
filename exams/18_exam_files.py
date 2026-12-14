'''
Практическое задание: Итоговая работа на файлы.
Раздел курса 18.1

Проверяет на знания:
1. Открытие файлов (open, with open)
2. Режимы работы с файлами ("r", "w", "a")
3. Чтение файлов (read, readline, readlines)
4. Запись файлов (write, join)
5. Работа с курсором файла (seek)
6. Обработка строк (strip, split, startswith, replace)
7. Подсчет статистики (len, count)
8. Сортировка данных из файлов (sorted, key)
9. Работа с аргументами функций (*args, **kwargs)
10. Алгоритмы поиска и замены (без регулярных выражений)
'''

# =============================================================================
# Задача 1: Подсчет количества строк в файле
# Описание: readlines() возвращает список строк. len() считает их количество.
# =============================================================================
name_file = input()

with open(name_file, "r") as file:
    text = len(file.readlines())
    
    print(text)


# =============================================================================
# Задача 2: Сумма цен из файла
# Описание: Построчное чтение. line[0] берет первый символ (знак валюты),
# line[1:] берет число. int() преобразует строку в число для сложения.
# =============================================================================
name_file = input()

with open(name_file, "r") as file:
    total = 0
    
    for line in file:
        dollar = line[0]
        cost = int(line[1:])
        total += cost
        
    print(f"${total}")
    

# =============================================================================
# Задача 3: Студенты, сдавшие экзамен
# Описание: Звездная распаковка (student, *grades) отделяет имя от оценок.
# all() проверяет, что ВСЕ оценки >= 65.
# =============================================================================
name_file = input()
students = []

with open(name_file, "r") as file:
    for line in file:
        student, *grades = line.split()
        
        if all(int(g) >= 65 for g in grades):
            students.append(student)
            
    print(len(students))        


# =============================================================================
# Задача 4: Поиск самых длинных слов
# Описание: read().split() читает весь файл в список слов.
# max(text, key=len) находит самое длинное слово.
# Цикл выводит все слова, чья длина совпадает с максимальной.
# =============================================================================
name_file = input()

with open(name_file, "r") as file:
    text = file.read().split()
    max_len = max(text, key=len)
    
    for word in text:
        if len(word) == len(max_len):
            print(word)


# =============================================================================
# Задача 5: Последние 10 строк файла
# Описание: readlines() читает все строки в список.
# Срез [-10:] берет последние 10 элементов (если файл меньше, возьмет все).
# =============================================================================
name_file = input()

with open(name_file, "r") as file:
    lines = file.readlines()
        
    for line in lines[-10:]:
        print(line.strip())


# =============================================================================
# Задача 6: Замена запрещенных слов (без учета регистра)
# Описание: Сложный алгоритм поиска и замены без регулярок.
# 1. list(text) превращает строку в список изменяемых символов.
# 2. lower_text нужен для поиска без учета регистра.
# 3. while True + find(word, start) ищет все вхождения слова.
# 4. start = pos + len(word) сдвигает поиск, чтобы не зациклиться.
# =============================================================================
text_file = input()
forbidden_file = input()

with open(text_file, "r") as f1, open(forbidden_file, "r") as f2:
    text = f1.read()
    forbidden_words = f2.read().split()

text_list = list(text)
lower_text = text.lower()

for word in forbidden_words:
    stars = "*" * len(word)
    start = 0
    
    while True:
        pos = lower_text.find(word, start)
        if pos == -1:
            break
            
        for i in range(pos, pos + len(word)):
            text_list[i] = "*"
            
        start = pos + len(word)

print("".join(text_list))


# =============================================================================
# Задача 7: Транслитерация текста
# Описание: Словарь с парами "кириллица: латиница". 
# Цикл по каждой букве. Если буква есть в словаре, берем замену.
# isupper() и capitalize() сохраняют регистр (заглавная остается заглавной).
# =============================================================================
def transliterate(name_file):
    
    d = {
          'а': 'a', 'к': 'k', 'х': 'h', 'б': 'b', 'л': 'l', 'ц': 'c', 'в': 'v', 'м': 'm', 'ч': 'ch',
          'г': 'g', 'н': 'n', 'ш': 'sh', 'д': 'd', 'о': 'o', 'щ': 'shh', 'е': 'e', 'п': 'p', 'ъ': '*',
          'ё': 'jo', 'р': 'r', 'ы': 'y', 'ж': 'zh', 'с': 's', 'ь': "'", 'з': 'z', 'т': 't', 'э': 'je',
          'и': 'i', 'у': 'u', 'ю': 'ju', 'й': 'j', 'ф': 'f', 'я': 'ya'
    }
    
    with open(name_file) as file, open("transliteration.txt", "w") as output_file:
        for line in file:
            new_line = ""
            
            for ch in line:
                if ch.lower() in d:
                    if ch.isupper():
                        new_line += d[ch.lower()].capitalize()
                    else:
                        new_line += d[ch.lower()]
                else:
                    new_line += ch
                    
            output_file.write(new_line)           
            
            
# =============================================================================
# Задача 8: Поиск функций без комментариев
# Описание: Чтение файла как текста. line.startswith("def ") ищет объявления.
# split()[1].split('(')[0] вытаскивает имя функции.
# Проверка предыдущей строки: если она не начинается с #, функция без комментария.
# =============================================================================
name_file = input()
no_comments = []

with open(name_file, "r") as file:
    lines = file.readlines()
    
    for i in range(len(lines)):
        line = lines[i].strip()
        
        if line.startswith("def "):
            func_name = line.split()[1].split('(')[0]
            
            if i > 0 and lines[i - 1].strip().startswith("#"):
                pass
            else:
                no_comments.append(func_name) 
                
if no_comments:
    print(*no_comments, sep="\n")
else:
    print("Best Programming Team")