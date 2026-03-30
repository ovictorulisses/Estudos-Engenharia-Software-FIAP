salario = float(input("Quanto você ganha agora? R$"))
porcentagem = float(input("Qual foi a porcentagem de aumento? "))

resultado = salario * (porcentagem / 100)
novo_salario = salario + resultado

print(f"Salário original: {salario:.2f}")
print(f"Aumento de: {porcentagem}")
print(f"Valor do aumento: {resultado:.2f}")
print(f"Novo salário: {novo_salario:.2f}")

