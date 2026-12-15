# Escreva um programa para aprovar o empréstimo bancário para a compra de uma casa.
# Pergunte o valor da casa, o salário do comprador e em quantos anos ele vai pagar.
# A prestação mensal não pode exceder 30% do salário ou então o empréstimo será negado.

print("Empréstimo Bancário")

# Informações para análise
valor_da_propriedade = float(input("Informe o valor total do imóvel: R$ ").replace(".", "").replace(",", "."))
salario_comprador = float(input("Agora informe o seu salário: R$ ").replace(".", "").replace(",", "."))
anos_para_quitar = int(input("Digite em quantos anos você irá quitar: "))

# Quantidade total em meses para pagamento das parcelas
total_meses = anos_para_quitar * 12

# Valor das parcelas mensais "valor total diluído ao longo dos meses"
valor_parcela_mensal = valor_da_propriedade / total_meses

# Porcentagem salarial comprometida para o financiamento
percentual_salario_comprometido = (valor_parcela_mensal / salario_comprador) * 100

print("\nInformações do seu financiamento")
print(f"Valor total do financiamento: R$ {valor_da_propriedade:,.2f}".replace(",", "X").replace(".", ",").replace("X", "."))
print(f"Valor mensal das parcelas: R$ {valor_parcela_mensal:,.2f}".replace(",", "X").replace(".", ",").replace("X", "."))
print(f"Quantidade total das parcelas {total_meses} meses")

print("\nAnalise do financiamento")
print(f"As parcelas mensais representam {percentual_salario_comprometido:.2f}% do seu salário")

if percentual_salario_comprometido > 30:
    print("Empréstimo não concedido")

elif percentual_salario_comprometido <= 30:
    print("Empréstimo concedido")
