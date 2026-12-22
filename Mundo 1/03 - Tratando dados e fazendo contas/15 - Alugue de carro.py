"""
Uma locadora cobra R$ 60,00 por dia de aluguel e R$ 0,15 por quilômetro percorrido. Receba a quantidade de dias de utilização e a distância percorrida. Calcule o valor total que o cliente deverá pagar.
"""
print(f"       🚗 Demonstrativo de locação")

# Entrada de dados
nome = input("Informe o seu nome: ")
dias = int(input("Quantos dias você deseja ficar com o carro: "))
distancia = int(input("Qual a distância que você irá percorrer: "))

custo_diarias = dias * 60
custo_quilometragem = distancia * 0.15

custo_total = custo_diarias + custo_quilometragem

# Ticket
print("""
====================================
      CALCULADORA DE LOCAÇÃO
====================================
""")

print(f"Nome do cliente: {nome}")
print(f"Dias de utilização: {dias}")
print(f"Distância a percorrer: {distancia} km")

print("\n        RESUMO DA LOCAÇÃO")
print("\nValor da diária:       R$ 60,00")
print("Valor por quilômetro:  R$  0,15")

print("\n------------------------------------")
print("DETALHAMENTO DOS CUSTOS")

print(f"\nPeríodo: {dias} dias")
print(f"Custo das diárias:     R$ {custo_diarias:.2f}")

print(f"\nDistância: {distancia} km")
print(f"Custo da quilometragem: R$ {custo_quilometragem:.2f}")

print(f"""\n
------------------------------------
VALOR TOTAL:           R$ {custo_total:.2f}
------------------------------------
""")

print("\n     ✅ LOCAÇÃO CALCULADA!")
