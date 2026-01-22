import random;
keep = (True)
sum1 = 0
sum2 = 0

while (keep):
    scan = str(input("Pulse para lanzar el dado. Pulse otra tecla e Intro para terminar: "))
    if (scan == ""):
        num1 = random.randint(1,6)
        num2 = random.randint(1,6)
        sum1 += num1
        sum2 += num2
        print("Jugador 1 - Tirada:", num1,"Suma:",sum1)
        print("Jugador 2 - Tirada:", num2, "Suma:", sum2)
    else:
        keep = False

if (sum1 > sum2):
    print("Jugador 1 gana")
else:
    print("Jugador 2 gana")
