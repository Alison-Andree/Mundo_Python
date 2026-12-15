# Escreva um programa que leia dois números inteiros e compare-os. mostrando
# na tela uma mensagem:
# 1. O primeiro valor é maior

# 2. O segundo valor é maior

# 3. Não existe valor maior, os dois são iguais

print("Comparador numérico")

n1 = int(input("Informe um valor inteiro: "))
n2 = int(input("Informe outro valor inteiro: "))

if n1 > n2:
    print("O primeiro valor é o MAIOR")

elif n2 > n1:
    print("O Segundo valor é o MAIOR")

else:
    print("Ambos os valores são IGUAIS!")
