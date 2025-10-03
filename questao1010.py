from decimal import Decimal
codigo1, quantidade1, valorUnitario1 = input().split()
codigo2, quantidade2, valorUnitario2 = input().split()
total = (int(quantidade1) * float(valorUnitario1)) + (int(quantidade2) * float(valorUnitario2))
print(f'VALOR A PAGAR: R$ {total:.2f}')