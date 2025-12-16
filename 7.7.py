n = int(input())

x = n
while x % 2 == 0 and x > 1:
    x //= 2

if x == 1:
    print("верно")
else:
    print("неверно")
