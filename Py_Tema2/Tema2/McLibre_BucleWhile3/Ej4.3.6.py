import random;
keep = True
while (keep):
    num1 = random.randint(1,6)
    num2 = random.randint(1,6)
    num3 = random.randint(1,6)
    print("Tirada:", num1,num2,num3)
    scan = input("Pulse Intro para volver a jugar. Pulse otra tecla e Intro para terminar: ")
    if (scan != ""):
        keep = False

print("Programa finalizado con exito.")