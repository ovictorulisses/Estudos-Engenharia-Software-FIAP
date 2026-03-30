salario = float(input("Quanto você ganhou esse mês? "))
porcentagem = 15

imposto = (salario * porcentagem) / 100
valor = salario - imposto

print(f"O desconto é: R${imposto:.2f}")
print(f"O salário a receber é: R${valor:.2f}")