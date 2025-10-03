while True:
    try:
        entrada = input()
        if not entrada:
            continue 
        m, n = map(int, entrada.split())

        if m <= 0 or n <= 0:
            break

        menor = min(m, n)
        maior = max(m, n)

        sequencia = list(range(menor, maior + 1))
        soma = sum(sequencia)

        print(' '.join(map(str, sequencia)) + f" Sum={soma}")

    except EOFError:
        break  
        continue  