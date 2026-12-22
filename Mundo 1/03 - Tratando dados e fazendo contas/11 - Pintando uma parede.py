"""
Uma parede precisa ser pintada. Receba sua largura e altura, calcule a área e informe quantos litros de tinta serão necessários. Considere que 1 litro de tinta cobre 2 m².
"""

print(f"       🎨 Calculadora de pintura")

largura = float(input("Digite a largura da parede: "))
altura = float(input("Digite a altura da parede: "))

area = largura * altura
rendimento = area / 2

print("\n------- RESULTADO DA PINTURA -------")

print(f"\nLargura da parede: {largura:.2f}m")
print(f"Altura da parede: {altura:.2f}m")


print(f"\nÁrea total: {area:.2f}m²")

print(f"\nRendimento da tinta: 2 m²/L")

print("\nQuantidade de tinta necessária:")
print(f"{rendimento:.2f} litros")

print("\n------------------------------------")
