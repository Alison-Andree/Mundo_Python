"""
Receba duas notas de um estudante e calcule sua média aritmética. Apresente as notas informadas e a média final.
"""

print("       📚 Boletim escolar")

nome = input("Qual o seu nome: ")
n1 = float(input("Informe a 1° nota: "))
n2 = float(input("Informe a 2° nota: "))

print("\n------- RESULTADO -------")

print("\nEstudante:",nome)

print("\nPrimeira nota:", n1)
print("Segunda nota:", n2)

print("\nMédia final:", (n1 + n2)/2)
