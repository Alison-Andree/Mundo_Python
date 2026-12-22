"""
Desenvolva um conversor que receba uma temperatura em graus Celsius e converta para Fahrenheit.
"""
print(f"""
====================================
     🌡️ Conversor de temperaturas
====================================
""")

celsius = float(input("Digite a temperatura em Celsius: "))
fahrenheit = celsius * (9/5) + 32

print("\n        RESULTADO DA CONVERSÃO")

print(f"\nTemperatura original:  {celsius:.2f}°C")
print("Unidade de origem:    Celsius")
print("Unidade de destino:   Fahrenheit")

print(f"""
------------------------------------
Temperatura convertida: {fahrenheit:.2f} °F
------------------------------------
""")

print("Fórmula utilizada: F = (C × 9/5) + 32")

print("\n     ✅ Conversão finalizada!")
