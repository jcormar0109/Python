import random;
keep = True
while (keep):
    cont = 1
    num1 = random.randint(1,6)
    num2 = random.randint(1,6)
    num3 = random.randint(1,6)

    if (num1 == num2):
        cont += 1

    if (num1 == num3):
        cont += 1

    if (num2 == num3):
        cont += 1
    print("Tirada:", num1,num2,num3)

    if (cont != 1):
        print("Hay",cont,"numeros iguales")
    else:
        print("No hay numeros iguales")
    scan = input("Pulse Intro para volver a jugar. Pulse otra tecla e Intro para terminar: ")
    if (scan != ""):
        keep = False

print("Programa finalizado con exito.")