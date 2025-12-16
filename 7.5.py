N = int(input())
a = 1
V = []

while a**3 <= N:
    V.append(a**3)
    a += 1

print(*V)
