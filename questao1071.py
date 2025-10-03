x = int(input())
Y = int(input())

inicio = min(X, Y) + 1
fim = max(X, Y)

soma = 0
for num in range(inicio, fim):
    if num % 2 != 0:
        soma += num

print(soma)