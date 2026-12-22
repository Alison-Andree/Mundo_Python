"""
Uma empresa decidiu conceder um aumento de 15% para seus funcionários. Receba o salário atual de um funcionário e calcule o novo salário após o reajuste.
"""
print(f"       💼 Demonstrativo de reajuste salarial")

print("""
====================================
       CALCULADORA DE REAJUSTE
              SALARIAL
====================================
""")

nome = input("\nInforme o seu nome: ")
salario = float(input("Qual é o seu salário atual: R$ "))

salario_reajustado = salario + (salario * 15 / 100)
percentual = salario * 15 / 100

salario_anual = salario * 12
salario_anual_reajustado = salario_reajustado * 12
diferenca_anual = salario_anual_reajustado - salario_anual

print("\nPercentual de reajuste: 15%")

print("""
\n====================================
       RESUMO DO REAJUSTE
====================================
""")

print(f"\nFuncionário: {nome}")

print(f"\nSalário anterior:        R$ {salario:.2f}")
print(f"Reajuste aplicado:       15%")
print(f"Valor do aumento:        R$ {percentual:.2f}")

print(f"""\n
------------------------------------
NOVO SALÁRIO:            R$ {salario_reajustado:.2f}
------------------------------------
""")

print(f"\nPROJEÇÃO ANUAL (12 MESES)")

print(f"\nSalário anual anterior: R$ {salario_anual:.2f}")
print(f"Salário anual reajustado: R$ {salario_anual_reajustado:.2f}")

print(f"\nDiferença anual:         R$  {diferenca_anual:.2f}")

print("""\n
====================================
     DEMONSTRATIVO FINALIZADO
====================================
""")
