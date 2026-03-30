distancia = float(input("Digite a distância percorrida em KM: "))

if distancia <= 100:
    print("R$ 10,00")
elif 100 < distancia <= 200:
    print("R$20,00")
else:
    print("30,00")