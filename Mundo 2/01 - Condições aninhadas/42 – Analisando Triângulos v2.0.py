#   Refaça o DESAFIO 35 dos triângulos, acrescentando o recurso de mostrar que tipo de triângulo será formado:

# 1. EQUILÁTERO: todos os lados iguais

# 2. ISÓSCELES: dois lados iguais, um diferente

# 3. ESCALENO: todos os lados diferente

print("Analisador de Triângulos")

A = float(input("Digite o 1° Segmento: "))
B = float(input("Digite o 2° Segmento: "))
C = float(input("Digite o 3° Segmento: "))

# verifica se as medidas são válias
if A <= 0 or B <= 0 or C <= 0:
    print("Medidas inválidas")

# verifica se é possível formar um triângulo retângulo
elif A + B <= C or A + C <= B or C + B <= A:
    print("Não é possível forma um triângulo")

elif A == B and B == C:
    print("Tipo do triângulo: Equilátero")

elif A == B or A == C or B == C:
    print("Tipo do triângulo: Isósceles")

else:
    print("Tipo do triângulo: Escaleno")
