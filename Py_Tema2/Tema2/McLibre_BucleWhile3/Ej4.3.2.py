import random;
keep = (True)
sum = 0

while (keep):
    scan = str(input("Pulse para lanzar el dado. Pulse otra tecla e Intro para terminar: "))
    if (scan == ""):
        num1 = random.randint(1,6)
        sum += num1
        print("Tirada:", num1,"Suma:",sum)
    else:
        keep = False

print("Programa terminado")
