# Leitura das horas
inicio, fim = map(int, input().split())

# Calcula a duração do jogo
if inicio < fim:
    duracao = fim - inicio
elif inicio > fim:
    duracao = 24 - inicio + fim
else:  # inicio == fim
    duracao = 24

print(f"O JOGO DUROU {duracao} HORA(S)")