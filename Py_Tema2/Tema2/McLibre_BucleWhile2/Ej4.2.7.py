min = int(input(f"Escriba un numero: "))
max = int(input(f"Escriba un numero mayor que {min}: "))
cant = 0

while (min >= max):
    max = int(input(f"{max} no mayor que {min}. Intentelo de nuevo "))

num1 = int(input(f"Escriba un numero entre {min} y {max}: "))
while (num1 <= max and num1 >= min):
    cant += 1
    num1 = int(input(f"Escriba un numero entre {min} y {max}: "))

if (cant == 0):
    print(f"No ha escrito ningun numero entre {min} y {max}.")
elif (cant == 1):
    print(f"Ha escrito {cant} numero entre {min} y {max}.")
else:
    print(f"Ha escrito {cant} numeros entre {min} y {max}.")