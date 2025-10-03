from _decimal import Decimal

a = int(input())
b = int(input())
c = int(input())

pi =  Decimal(3.14159)

areaTriangulo = (a * c) / 2
areaCirculo = pi * c ** 2
areaTrapezio = ((a + b) *c) / 2
areaQuadrado =  b * b
areaRetangulo = a * b

print(f'TRIANGULO: {areaTriangulo:.3f}')
print(f'CIRCULO: {areaCirculo:.3f}')
print(f'TRAPEZIO: {areaTrapezio:.3f}')
print(f'QUADRADO: {areaQuadrado:.3f}')
print(f'RETANGULO: {areaRetangulo:.3f}')