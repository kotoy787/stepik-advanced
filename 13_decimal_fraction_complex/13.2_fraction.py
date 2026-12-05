# Для чисел из списка numbers 
# Нужно вывести в формате <десятичное число> = <обыкновенная дробь>
from fractions import Fraction

numbers = ['3.1415', '-2.8', '4.123', '7.856'] 

for digit in numbers:
    print(f"{digit} = {Fraction(digit)}")
    
# Подается строка s в которой хранятся десятичные числа
# Нужно вывести сумму минимального и максимального числа в виде обыкновенной дроби
from fractions import Fraction

s = '0.21 74.5 12.3 -11.77 48.6542 114.55'
numbers = [Fraction(digit) for digit in s.split()]

print(min(numbers) + max(numbers))  

# Подается две дроби в формате a/b
# Нужно написать программу которая вычисляет сумму вычитание умножение и деление этих дробей
from fractions import Fraction

n, m = input(), input()

print(f"{n} + {m} = {Fraction(n) + Fraction(m)}")
print(f"{n} - {m} = {Fraction(n) - Fraction(m)}")
print(f"{n} * {m} = {Fraction(n) * Fraction(m)}")
print(f"{n} / {m} = {Fraction(n) / Fraction(m)}")

#
from fractions import Fraction as F

n = int(input())
res = 0
        
for i in range(1, n + 1):
    res += F(1, i**2)
    
print(res)

#
from fractions import Fraction as F
from math import factorial 

n = int(input())
res = 0

for i in range(1, n + 1):
    res += F(1, factorial(i))
    
print(res)      
