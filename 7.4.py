x = int(input("Введите целое число X: "))

s = 0
for i in range(1, x + 1):
    s += i

print("Сумма первых", x, "натуральных чисел =", s)
