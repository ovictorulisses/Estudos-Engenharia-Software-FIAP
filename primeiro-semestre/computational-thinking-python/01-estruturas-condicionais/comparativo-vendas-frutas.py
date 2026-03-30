macas = int(input("quantas maças foram vendidas?" ))
bananas = int(input("quantas bananas fora vendidas?" ))

if macas > bananas:
    print("Foram vendidas mais maças do que bananas")
elif bananas > macas:
    print("foram vendidas mais bananas do que maças")
else:
    print("Foram vendidas uma quantidade igual de maças e bananas")