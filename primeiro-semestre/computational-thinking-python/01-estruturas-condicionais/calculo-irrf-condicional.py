salario = float(input("Quanto você ganhou esse mês? "))

if salario <= 1621.00:
    print("7,5%")
elif 1621.00 < salario < 2902.84:
    print("9%")
elif 2902.84 < salario < 4354.27:
    print("12%")
elif 4354.27 < salario < 8475.55:
    print("14%")
else:
    print("Mais de 14%")