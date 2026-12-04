# Подается строка вещественных чисел через пробел 
# Нужно посчитать сумму минимального и максимального числа в строке
from decimal import *

s = '0.0 5.42 8.63 10.25 1.6 -8.5 -13.0'
numbers = [Decimal(digit) for digit in s.split()]

print(min(numbers) + max(numbers))

# Вывести сумму всех чисел в строке
# Вывести 5 самых больших чисел в строке в порядке убывания
s = '12.3 1.8 3.6 -1.2 0.5 -14.2 86.5 10.3'

from decimal import *

digits = sorted([Decimal(digit) for digit in s.split()])

print(sum(digits))
print(*digits[:-6:-1], end=" ")

# Нужно посчитать сумму минимального и максимальной цифры в числе
from decimal import Decimal

d = Decimal(input())
digits = [int(ch) for ch in str(d) if ch.isdigit()]

print(max(digits) + min(digits))

# Написать программу которая выводит значение выражения ed+ln(d)+lg(d)+√d
from decimal import Decimal

d = Decimal(input())

res = d.exp() + d.ln() + d.log10() + d.sqrt()
print(res)