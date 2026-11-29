# Заменить буквы-омоглифы на буквы русского алфавита
def replace_homoglyphs(text):
    homoglyphs = {
    'e': 'е', 'y': 'у', 'o': 'о', 'p': 'р', 'a': 'а',
    'ʍ': 'м', 'ʙ': 'в', 'Φ': 'Ф', 'k': 'к', 'x': 'х',
    'c': 'с', 'E': 'Е', 'T': 'Т', 'ȹ': 'ф', 'Ͷ': 'И',
    'ʜ': 'н', 'O': 'О', 'P': 'Р', 'A': 'А', 'H': 'Н',
    'K': 'К', 'Ƅ': 'ь', 'ͷ': 'и', 'ɯ': 'ш', 'X': 'Х',
    'C': 'С', 'B': 'В', 'M': 'М', 'π': 'п', '3': 'З',
    'Γ': 'Г', 'ʮ': 'ч',
}
    for key in homoglyphs:
        if key in text:
            text = text.replace(key, homoglyphs[key])
    return text      

# Написать функцию где ключ - буква
# А значение - индексы буквы в слове
def transform(text):
    res = {}
    
    for i in range(len(text)):
        ch = text[i]
        if ch not in res:
            res[ch] = {i}
        else:
            res[ch].add(i)
            
    return res

# Написать функцию которая принимает 3 аргумента
# ip адрес по которому хочет перейти пользователь
# Натуральное число (от 1 до 2) режим работы
# Словари white list и black list 
# В которых хранятся ip адреса запрещенных и разрешенных сайтов
# Если режим работы 1 (разрешенно то что не в black list)
# Если режим работы 2 (запрещено все кроме того что в white list)
# Нужно вывести ДА или НЕТ если пользователь (не) получает доступ к сайту
black_list = [
    '45.34.12.200', '78.91.204.34', 
    '78.94.127.35', '96.124.37.82',
]
white_list = [
    '14.231.64.173', '75.34.2.179',
]
ip_access_lists = {
    'black list': black_list, 
    'white list': white_list,
}

def is_access_allowed(ip_address, mode, ip_access_lists):
    if mode == 1:
        if ip_address in black_list:
            return("НЕТ")    
    
    elif ip_address not in white_list:
        return("НЕТ")
    
    return("ДА")   

print(
    is_access_allowed(
        '224.27.189.35',
        1, 
        ip_access_lists,
    )
) 

# Написать функцию которая принимает 2 аргумента
# data1 - первый словарь, data2 - второй словарь
# Нужно вывести результат сравнения словарей в словаре
# added - ключ есть в втором но отсутствует в первом
# deleted - ключ есть в первом но отсутствует во втором
# changed - ключ есть и в первом и во втором но значения разные
# unchanged - ключ и в первом и во втором и значения без изменений
def dict_diff(data1, data2):
    res = {} 
    
    for key in data1:
        if key not in data2:
            res[key] = "deleted"
        else:
             if data1[key] == data2[key]:
                res[key] = "unchanged"
             else:
                res[key] = "changed"
                
    for key in data2:
        if key not in data1:
            res[key] = "added"
                
    return res            

# Нужно написать функцию которая принамает 2 аргумента
# url адрес сайта
# query словарь с параметрами
# Нужно вывести query string со значениями разделенными символами = 
# Которые указываются после символа ?
# Если параметров несколько нужно разделить их &
def add_query_string(url, query):
    if not query:
        return url
    
    params = ""
    for key, value in query.items():
        pair = str(key) + "=" + str(value) 
        
        if params == "":
            params = pair
        else:
            params = params + "&" + pair
        
    return url + "?" + params

print(add_query_string('pygen.ru', {'per': '10', 'page': 1}))

# Нужно написать функцию списка продуктов с заменой продуктов на эмодзи
# Если эмодзи есть в списке то нужно заменить слово на него
def print_product_list(product_list):
    products = {
    'яблоко': '🍎', 'хлеб': '🍞', 'конфеты': '🍬', 'лимон': '🍋',
    'морковь': '🥕', 'огурец': '🥒', 'помидор': '🍅', 'яйцо': '🥚',
    'чеснок': '🧄', 'авокадо': '🥑', 'спички': '🥢', 'соль': '🧂',
    'филе говядины': '🥩', 'киви': '🥝', 'лук': '🧅', 'сыр': '🧀',
}
    res = {}
    
    for product in product_list:
        if product in products:
            key = products[product]
        else:
            key = product
            
        res[key] = product_list.count(product)
        
    for key, value in res.items():
        print(f"{key}: {value}")

# Написать функцию которая проверяет
# Можно ли из букв letters собрать слово word
def scrabble(letters, word):
    letters = letters.lower()
    word = word.lower()
    
    letters_count = {}
    for ch in letters:
        letters_count[ch] = letters_count.get(ch, 0) + 1
        
    word_count = {}
    for ch in word:
        word_count[ch] = word_count.get(ch, 0) + 1    
    
    for ch, need in word_count.items():
        if letters_count.get(ch, 0) < need:
            return False
        
    return True