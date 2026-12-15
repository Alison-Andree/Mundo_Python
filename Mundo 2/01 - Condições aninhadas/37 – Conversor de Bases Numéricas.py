#   Escreva um programa em Python que leia um número inteiro qualquer e peça para o usuário escolher qual será a base de conversão:
# 1 para binário
# 2 para octal
# 3 para hexadecimal.

print("Conversor de bases")

numero = int(input("Digite um número inteiro: "))

print("\nSelecione a base desejada")
print("1 - Binário")
print("2 - Octal")
print("3 - Hexadecimal")
print("0 - Sair")

escolha = int(input("Sua escolha: "))

if escolha == 1:
    print(bin(numero))

elif escolha == 2:
    print(oct(numero))

elif escolha == 3:
    print(hex(numero))

elif escolha == 0:
    print("Programa encerrado!")
    exit()

else:
    print("Opção inválida")
    print("Programa encerrado!")
