horas = float(input("Digite a hora atual(formato 24 horas): "))

if 8 <= horas < 18:
    print("Acesso libertado")
else:
    print("Acesso negado")