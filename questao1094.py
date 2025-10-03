N = int(input())

total_cobaias = 0
coelhos = 0
ratos = 0
sapos = 0

for _ in range(N):
    entrada = input().split()
    quantidade = int(entrada[0])
    tipo = entrada[1]

    total_cobaias += quantidade

    if tipo == 'C':
        coelhos += quantidade
    elif tipo == 'R':
        ratos += quantidade
    elif tipo == 'S':
        sapos += quantidade

percentual_coelhos = (coelhos / total_cobaias) * 100
percentual_ratos = (ratos / total_cobaias) * 100
percentual_sapos = (sapos / total_cobaias) * 100

print(f"Total: {total_cobaias} cobaias")
print(f"Total de coelhos: {coelhos}")
print(f"Total de ratos: {ratos}")
print(f"Total de sapos: {sapos}")
print(f"Percentual de coelhos: {percentual_coelhos:.2f} %")
print(f"Percentual de ratos: {percentual_ratos:.2f} %")
print(f"Percentual de sapos: {percentual_sapos:.2f} %")