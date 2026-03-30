peso = float(input("Digite seu pego (KG): "))
altura = float(input("Digite sua altura (m): "))

IMC = peso / (altura **2 )
print(f"Seu IMC é: {IMC:.2f}")

if IMC < 18.5:
    print("abaixo do peso")
elif 18.5 <= IMC < 25:
    print("peso normal")
else:
    print("você está acima do peso.")