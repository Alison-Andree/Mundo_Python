"""
Desenvolva um programa que receba um valor em reais e uma cotação do dólar informada pelo usuário. Calcule quantos dólares podem ser comprados com o valor disponível.
"""
print(f"       💱 Conversor de moedas")

real = float(input("Digite o valo disponível em reais: "))
cotacao = float(input("Informe a cotação atual do dólar: "))

dollar = real / cotacao

print("\n------ RESULTADO DA CONVERSÃO ------")

print(f"\nValor disponível: R$ {real:.2f}")
print(f"Cotação do dólar: R$ {cotacao}")

print(f"\nValor convertido: US$ {dollar:.2f}")

print("\n------------------------------------")
