valores = []

for i in range(100):
    n = int(input())
    valores.append(n)

maior = max(valores)

posicao = valores.index(maior) + 1
 
print(maior)
print(posicao)