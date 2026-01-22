import random
min = int(input("Valor minimo: "))
max = int(input("Valor maximo: "))
num1 = random.randint(min, max)
print("Intente adivinar un numero entre 0 y 100")
num2 = int(input("Escriba un numero: "))
cont = 1;
while (num1 != num2):
    cont += 1

    if (num1 > num2):
        num2 = int(input(("Demasiado pequeño, intentelo de nuevo: ")))

    if (num2 > num1):
        num2 = int(input("Demasiado grande, intentelo de nuevo: "))
print("Acerto! Le ha costado",cont,"intentos")
