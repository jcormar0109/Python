import random
import time
amount = 0
keep = True
cont = 0
sec = 0
tries = 0
min = 999999999999999999999999999999999999999999999
while (True):
    limit = int(input("¿Cuantas operaciones correctas debe contestar para terminar: "))
    if (limit != 0):
        break
    else:
        print("El numero de operaciones debe ser mayor que 0")

print("Escriba el resultado de las siguientes operaciones:")
while keep:
    keep2 = True
    tries = 0
    cont = 0
    while keep2:
        num1 = random.randint(1,100)
        num2 = random.randint(1,100)
        amount = num1 + num2
        start = time.time()
        scan = int(input(f"{num1} + {num2} = "))
        tries += 1

        if (scan == amount):
            print("Respuesta correcta!\n")
            cont +=1
        else:
            print("Respuesta incorrecta.\n")

        if (cont == limit):
            end = time.time()
            sec = end - start
            keep2 = False
            if (min > sec):
                min = sec
        print("Ha tardado", int(sec), "segundos en contestar", cont, "operaciones en", tries,"intentos.")

    resp = input("Quiere probar otra vez?")
    if resp.lower() != "s":
        keep = False
print("Su tiempo minimo ha sido",int(min),"segundos.\nPrograma terminado.")