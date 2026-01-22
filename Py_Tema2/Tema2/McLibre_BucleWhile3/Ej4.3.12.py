import random
import time
amount = 0
keep = True
cont = 0
sec = 0
tries = 0
start = time.time()
while (True):
    limit = int(input("¿Cuantas operaciones correctas debe contestar para terminar: "))
    if (limit != 0):
        break
    else:
        print("El numero de operaciones debe ser mayor que 0")

print("Escriba el resultado de las siguientes operaciones:")
while keep:
    num1 = random.randint(1,100)
    num2 = random.randint(1,100)
    amount = num1 + num2
    scan = int(input(f"{num1} + {num2} = "))
    tries += 1

    if (scan == amount):
        print("Respuesta correcta!\n")
        cont +=1
    else:
        print("Respuesta incorrecta.\n")

    if (cont == limit):
        keep = False
        end = time.time()
        sec = end - start
print("Ha tardado",int(sec),"segundos en contestar",cont,"operaciones en",tries,"intentos.\nPrograma terminado.")