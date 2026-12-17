#   A Confederação Nacional de Natação precisa de um programa que leia o ano de nascimento de um atleta e mostre sua categoria, de acordo com a idade:

# 1. Até 9 anos: MIRIM

# 2. Até 14 anos: INFANTIL

# 3. Até 19 anos: JÚNIOR

# 4. Até 25 anos: SÊNIOR

# 5. Acima de 25 anos: MASTER
from datetime import date

print("Classificação de Atletas")

ano_nascimento = int(input("Informe aqui seu ano de nascimento: "))

idade = date.today().year - ano_nascimento

print(f"O Atleta têm {idade}")

if idade <= 9:
    print("Classificação: MIRIM")

elif idade <= 14:
    print("Classificação: INFANTIL")

elif idade <= 19:
    print("Classificação: JÚNIOR")

elif idade <= 25:
    print("Classificação: SÊNIOR")

elif idade <= 40:
    print("Classificação: MASTER")

else:
    print("Só é permitido participantes de até 40 anos")
