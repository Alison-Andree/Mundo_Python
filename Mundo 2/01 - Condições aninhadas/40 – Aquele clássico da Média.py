#   Crie um programa que leia duas notas de um aluno e calcule sua média mostrando uma mensagem no final, de acordo com a média atingida:

# 1. Média abaixo de 5.0: REPROVADO

# 2. Média entre 5.0 e 6.9: RECUPERAÇÃO

# 3. Média 7.0 ou superior: APROVADO

print("Calculadora de Média")

n1 = float(input("Informe a primeira nota: "))
n2 = float(input("Informe a segunda nota: "))
n3 = float(input("Informe a terceira nota: "))
n4 = float(input("Informe a quarta nota: "))

media = (n1 + n2 + n3 + n4) / 4

if media < 5.0:
    pontos_faltantes = 7 - media
    print("Infelizmente você foi REPROVADO 🥲")
    print(f"Faltou {pontos_faltantes} pontos para completar a média")

elif media >= 5.0 and media <= 6.9:
    pontos_faltantes = 7 - media
    print("Você está de RECUPERAÇÃO 🙂")
    print(f"Você precisará de {pontos_faltantes} pontos a mais para ser aprovado!")
    
else:
    print("Parabéns, você está APROVADO 🎉")


