import random;
amount = 0
keep = True
cont = 0
print("Escriba el resultado de las siguientes operaciones:")
while keep:
    num1 = random.randint(1,100)
    num2 = random.randint(1,100)
    amount = num1 + num2
    scan = int(input(f"{num1} + {num2} = "))

    if (scan == amount):
        print("Respuesta correcta!\n")
        cont +=1
    else:
        print("Respuesta incorrecta.\n")

    if (cont == 5):
        keep = False

print("Programa terminado.")