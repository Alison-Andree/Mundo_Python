# Receba um número real e apresente somente sua parte inteira.
from math import trunc

print(f"       🔍 Decomposição do número")

numero = float(input("Informe um número com casa decimal: "))

parte_inteira = int(numero)
parte_decimal = numero - parte_inteira

print("-------- RESULTADO --------")

print(f"\nNúmero informado: {numero}")

print(f"\nParte inteira:    {trunc(numero)}")
print(f"Parte decimal:    {parte_decimal:.3f}")

print("""\n
---------------------------
     ✅ Análise finalizada!
""")
