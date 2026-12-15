#   Faça um programa que leia o ano de nascimento de um jovem e informe, de acordo com a sua idade, se ele ainda vai se alistar ao serviço militar, se é a hora exata de se alistar ou se já passou do tempo do alistamento. Seu programa também deverá mostrar o tempo que falta ou que passou do prazo.
from datetime import date

print("Alistamento Militar")

ano_atual = date.today().year

ano_nascimento = int(input("Informe seu ano de nascimento: "))

idade_atual = ano_atual - ano_nascimento

print(f"Quem nasceu em {ano_nascimento} têm {idade_atual} anos em {ano_atual}")

if idade_atual < 18:
    anos_faltante = 18 - idade_atual
    ano_alistamento = ano_atual + anos_faltante
    print(f"Ainda faltam {anos_faltante} anos para seu alistamento")
    print(f"Seu alistamento será em {ano_alistamento}")


elif idade_atual > 18:
    anos_excedentes = idade_atual - 18
    ano_alistamento = ano_atual - anos_excedentes
    print(f"Seu alistamento deveria ter ocorrido há {anos_excedentes} anos atrás")
    print(f"O ano do seu alistamento foi em {ano_alistamento}")

else:
    print("Este é o seu ano de alistamento")
    print("Você deve se alistar IMEDIATAMENTE")
