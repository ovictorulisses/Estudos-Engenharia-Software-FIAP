despesa = float(input("Digite o total de despesas do mês (R$): "))

if despesa >= 3000:
    ultrapassou = despesa - 3000
    print(f"Atenção! Você ultrapassou o limite do orçamento em R$ {ultrapassou:.2f}.")
else:
    limite_restante = 3000 - despesa
    print(f"Você ainda está dentro do limite. Seu limite restante é de R$ {limite_restante:.2f}.")