"""
Receba o preço original de um produto e o percentual de desconto. Calcule o valor descontado e apresente o preço final.
"""

print(f"       🏷️ Comprovante de desconto")

nome_do_produto = input("Qual o produto que você está comprando: ")
preco_do_produto = float(input("Qual o preço do produto: "))
quantidade_produto = int(input("Informe a quantidade do produto: "))

subtotal = quantidade_produto * preco_do_produto

preco_final = subtotal - (subtotal * 15 /100)
valor_do_desconto = subtotal * 15 /100

print("\n====================================")
print("           RESUMO DA COMPRA")
print("====================================")

print(f"\nProduto: {nome_do_produto}")
print(f"Quantidade: {quantidade_produto} unidades")

print(f"\nPreço unitário:         R$ {preco_do_produto:.2f}")
print(f"Subtotal:               R$ {subtotal:.2f}")

print("\nDesconto aplicado:      15%")
print(f"Valor descontado:       R$ {valor_do_desconto:.2f}")

print("\n------------------------------------")
print(f"PREÇO FINAL:            R$ {preco_final:.2f}")
print("------------------------------------")

print(f"\nEconomia total:         R$ {valor_do_desconto:.2f}")

print("\n====================================")
print("        OBRIGADO PELA COMPRA!")
print("====================================")
