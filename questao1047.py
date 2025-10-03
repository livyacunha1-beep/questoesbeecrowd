h_inicio, m_inicio, h_fim, m_fim = map(int, input().split())

inicio_total = h_inicio * 60 + m_inicio
fim_total = h_fim * 60 + m_fim
duracao_total = fim_total - inicio_total
if duracao_total <= 0:
    duracao_total += 24 * 60  # ajusta para jogos que passam da meia-noite

duracao_horas = duracao_total // 60
duracao_minutos = duracao_total % 60

print(f"O JOGO DUROU {duracao_horas} HORA(S) E {duracao_minutos} MINUTO(S)")