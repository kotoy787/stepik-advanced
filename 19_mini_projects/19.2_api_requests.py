'''
Мини-проекты 19.2: Библиотека requests, работа с API.
Раздел курса 19.2.

Проверяет на знания:
1. Отправка GET-запросов через requests.get()
2. Передача параметров через params
3. Парсинг JSON-ответа через response.json()
4. Навигация по вложенным структурам (data['weather'][0])
5. Работа со списками и генераторами
6. Функции min/max с ключом
7. Обработка словарей и циклов
'''

# =============================================================================
# Задача 1: Погода на сегодня в Белгороде
# Описание: GET-запрос к wttr.in с параметром format=j1 (JSON).
# data['weather'][0] — прогноз на сегодня.
# Достаем дату, максимальную/минимальную температуру и толщину снега.
# =============================================================================
import requests

response = requests.get(
    'https://wttr.in/Belgorod', params={'format': 'j1'}                      
)

data = response.json()
today = data['weather'][0]

print(f"На сегоднешний день {today['date']} в Белгороде:")
print(f"Максимальная температура за день {today['maxtempC']} °C")
print(f"Минимальная температура за день {today['mintempC']} °C")
print(f"Толщина снега составляет {today['totalSnow_cm']} см")


# =============================================================================
# Задача 2: Прогулка с 12:00 до 18:00 в Перми
# Описание: Фильтруем почасовой прогноз по времени (1200–1800).
# min() с ключом находит минимальную ощущаемую температуру.
# max() находит максимальную вероятность осадков (дождь или снег).
# =============================================================================
import requests

response = requests.get(
    'https://wttr.in/Perm', params={'format': 'j1'}
)

data = response.json()

hours = data['weather'][0]

walk_hours = [
    hour for hour in hours if 1200 <= int(hour['time']) <= 1800
]

min_temperature = min(int(hour['FellsLikeC']) for hour in walk_hours)

max_precipitation_probability = (
    max(int(hour['chanceofrain']), int(hour['chanceofsnow']))
    for hour in walk_hours
)

print(f'Минимальная ощущаемая температура: {min_temperature} °C')
print(f'Максимальная вероятность осадков: {max_precipitation_probability}%')


# =============================================================================
# Задача 3: Куда ехать Тимуру (лучшая погода)
# Описание: Для каждого человека из словаря team запрашиваем погоду в его городе.
# data['weather'][2]['hourly'] — почасовой прогноз на послезавтра.
# max() находит максимальную ощущаемую температуру за день.
# Сравниваем температуры и выбираем человека с самым теплым городом.
# =============================================================================
import requests

names = {
    "Антон": "Пермь",
    "Света": "Владикавказ",
    "Артур (старший)": "Новосибирск",
    "Валера": "Челябинск",
    "Артур (младший)": "Альметьевск",
}

best_person = None
best_city = None
best_temperature = None

for person, city in names.items():
    response = requests.get(
        f'https://wttr.in/{city}', params={'format': 'j1'}
    )
    
    data = response.json()
    hours = data['weather'][2]['hourly']
    
    max_temperature = max([int(hour['FellsLikeC']) for hour in hours])
    
    if best_temperature is None or max_temperature > best_temperature:
        best_temperature = max_temperature
        best_person = person
        best_city = city
    
print()
print(f"Тимуру лучше ехать к {best_person}", f"в {best_city}: {best_temperature} °C.")