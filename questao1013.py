num1, num2, num3 = input().split()
a = int(num1)
b = int(num2)
c = int(num3)
maiorAB = (a + b + abs(a - b))  / 2
resultado = (maiorAB + c + abs(maiorAB - c)) / 2
print(f'{resultado:.0f} eh o maior')