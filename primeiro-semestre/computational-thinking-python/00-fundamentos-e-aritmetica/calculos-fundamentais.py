potencia = float(input("Digite o valor da potencia: "))
tensao = float(input("Digite o valor da tensao: "))

resistencia = (tensao**2) / potencia

print(f"O respectivo valor da resistência é {resistencia:.2f}")                

###############################################################################

#Ex.3 - Retorne o valor final da equação do segundo grau, tendo em vista que o usuário poderá
inserir o valor de X.

#10X+ 5X + 2 = 0

x = float(input("Digite o valor de x: "))
x = (10*x) + (5*x) + (2)

print(f"O valor de x é: {x:.2f}")

###############################################################################

#Ex. 4 - Sabendo que a equeção de Energia é E = mxC**2, calcule o valor de E, tendo em vista
#que o usuário poderá inserir o valor de m. Sabendoo que C é 3,0 x 10 m/s

299792458

m = float(input("qual o valor da massa: "))
c = 3*10**8
E = m * c**2

print(f"o valor de E é: {E:}")

#Ex. 5 - Solicite um valor de temperatura em fahrenheit e transforme para Graus celsius.
#C = (F -32) / 1,8

F = float(input("Digite a temperatura em fahrenheit: "))
c = (F - 32) / 1.8

print(f"O valor em graus é: {c}")

#Ex. 6 - Para a equação a^2 = b^2 + c^2. calcule o valor de b, sabendo que o usuário poderá
inserir os valores de a e c 

import math

a = float(input("qual o valor de a? "))
c = float(input("qual o valor de c? "))
b = a**2 - c**2


print(f"O valor de b é {b}")

#Ex. 7 Escreva um programa que leia a quantidade de dias, horas, minutos e segundos
do usuário. Calcule o total em segundos.

import math

dia = float(input("fale um dia: "))
horas = float(input("fale um horario: "))
minutos = float(input("fale um valor em minutos: "))

resultado = (dia * 86400) + (horas * 3600) + (minutos * 60)

print(f"o total em segundos é: {resultado}")

#Ex. 8 - Faça um programa que solicite o preço de uma mercadoria e o percentual de desconto.
#Exiba o valor do desconto e o preço a pagar.

preço = float(input("Qual o preço da mercadoria? "))
desconto = float(input("Qual o percentual de desconto? "))
resultado = preço 







