a, b, c = map(int, input().split())

original = [a, b, c]

ordenada = sorted(original)

for num in ordenada:
    print(num)

print()

for num in original:
    print(num)