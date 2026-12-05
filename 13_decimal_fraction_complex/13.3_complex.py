#
numbers = [2 + 2j, 3 - 4j, 10 + 6j, -4 + 12j, 12 - 5j]

best = numbers[0]

for num in numbers:
    if abs(num) > abs(best):
        best = num

print(best)
print(abs(best))

#
a = complex(input())
b = complex(input())

print(f"{a} + {b} = {a + b}")
print(f"{a} - {b} = {a - b}")
print(f"{a} * {b} = {a * b}")

#
n = int(input())
z1 = complex(input())
z2 = complex(input())

result = z1**n + z2**n + z1.conjugate() ** n + z2.conjugate() ** (n + 1)

print(result)
