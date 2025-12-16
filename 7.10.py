prev = float(input())       # первое значение
count = 0

while True:
    cur = float(input())    # текущее значение
    if cur == 0:            # конец ввода
        break
    if cur < prev:          # уменьшение температуры
        count += 1
    prev = cur

print(count)
