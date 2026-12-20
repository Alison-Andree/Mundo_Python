"""
Crie um programa que receba uma informação digitada pelo usuário e apresente: o valor recebido; seu tipo primitivo; se contém apenas espaços; se é numérico; se é alfabético; se é alfanumérico; se está em maiúsculas; se está em minúsculas; e se está capitalizado (primeira letra de cada palavra em maiúscula).
"""


print("       ANALISADOR DE DADOS")

dado = input("Digite algo que desejar: ")

print("\n--- ANÁLISE DOS DADOS ---")

print("Tipo primitivo:", type(dado))
print("Contém apenas espaços:", dado.isspace())
print("Contém apenas números:", dado.isnumeric())
print("Contém apenas letras:", dado.isalpha())
print("Contém letras e/ou números:", dado.isalnum())

print("\n--- ANÁLISE DE CAPITALIZAÇÃO ---")

print("Está capitalizado:", dado.istitle())
print("Está em maiúsculas:", dado.isupper())
print("Está em minúsculas:", dado.islower())



