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

