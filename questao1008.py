from _decimal import Decimal

numero = int(input(''))
horas_trabalhadas = int(input(''))
valor_hora = Decimal(input(''))
salario = horas_trabalhadas * valor_hora
print(f'NUMBER = {numero}')
print(f'SALARY = U$ {salario.__round__(2)}')