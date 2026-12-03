# С помощью метода Монте-Карло найти площадь области в квадрате с площадью 16
# -2 <= x <= 2
# -2 <= y <= 2
# x3 + y4 + 2 >= 0
# 3x + y2 <= 2
import random

n = 10**6
k = 0
s0 = 16

for _ in range(n):
    x = random.uniform(-2, 2)
    y = random.uniform(-2, 2)
    
    if x ** 3 + y ** 4 + 2 >= 0 and 3 * x + y ** 2 <= 2:
        k += 1

print((k/n)*s0)

# С помощью метода Монте-Карло найти площадь круга в квадрате с площадью 4 
# Уравнение единичной окружности имеет вид x2+y2 = 1
import random

n = 10**6
k = 0
s0 = 4

for _ in range(n):
    x = random.uniform(-1, 1)
    y = random.uniform(-1, 1)
    
    if x ** 2 + y ** 2 <= 1:
        k += 1
        
print((k/n)*s0)