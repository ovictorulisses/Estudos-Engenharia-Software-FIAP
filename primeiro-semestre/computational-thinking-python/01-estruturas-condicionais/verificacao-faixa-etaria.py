idade = int(input("digite sua idade: "))

if idade <= 11: 
    print("criança")
elif 11 < idade < 18:
    print("adolescente")
elif 18 <= idade < 40:
    print("jovem adulto")
elif 40 <= idade < 60:
    print("meia idade")
else:
    print("idoso")