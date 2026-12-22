"""
Crie um conversor que receba uma medida em metros e apresente seu equivalente em quilômetros, hectômetros, decâmetros, decímetros, centímetros e milímetros.
"""
print("       📐 Conversor de medidas")

mt = float(input("Digite um valor em metros: "))

print("\n------- CONVERSÃO -------")

print(f"\nMedida original: {mt} metros")

print(f"\n{mt} metros equivalem a:")

print(f"\nQuilômetros: {mt / 1000:.4f} km")
print(f"Hectômetros: {mt / 100:.3f} hm")
print(f"Decâmetros: {mt / 10:.2f} dam")
print(f"Metros: {mt}m")
print(f"Decímetros: {int(mt * 10)} dm")
print(f"Centímetros: {int(mt * 100)} cm")
print(f"Milímetros: {int(mt * 1000)} mm")

print("\n-------------------------")
