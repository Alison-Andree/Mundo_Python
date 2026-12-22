"""
Desenvolva um programa que receba os valores dos dois catetos de um triângulo retângulo e calcule o comprimento da hipotenusa.
"""
from math import hypot

print(f"       📐 Calculadora de hipotenusa")

cateto_1 = float(input("\nDigite o primeiro cateto: "))
cateto_2 = float(input("Digite o segundo cateto: "))

print("\n-------- RESULTADO --------")

print(f"\nPrimeiro segmento:    {cateto_1:.2f} cm")
print(f"Segundo segmento:      {cateto_1:.2f} cm")

print("\nCálculo de Pitágoras:")
print("3² + 4² = 25")

print(f"\nHipotenusa: {hypot(cateto_1, cateto_2):.2f} cm")

print("""
---------------------------
     ✅ Cálculo finalizado!
""")
