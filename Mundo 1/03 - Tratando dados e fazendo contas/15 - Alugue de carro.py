"""
Uma locadora cobra R$ 60,00 por dia de aluguel e R$ 0,15 por quilômetro percorrido. Receba a quantidade de dias de utilização e a distância percorrida. Calcule o valor total que o cliente deverá pagar.
"""
print(f"       🚗 Demonstrativo de locação")

# Entrada de dados
nome = input("Informe o seu nome: ")
dias = int(input("Quantos dias você deseja ficar com o carro: "))
distancia = int(input("Qual a distância que você irá percorrer: "))

# Ticket
print("""
====================================
      CALCULADORA DE LOCAÇÃO
====================================
""")

print(f"\nNome do cliente: {nome}")
print(f"Dias de utilização: {dias}")
print(f"Distância a percorrer: {distancia} km")
