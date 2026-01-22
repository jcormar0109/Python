import random;
keep = (True)

while (keep):
    scan = str(input("Pulse para lanzar el dado. Pulse otra tecla e Intro para terminar: "))
    if (scan == ""):
        num1 = random.randint(1,6)
        print("Tirada:", num1)
    else:
        keep = False

print("Programa terminado")
