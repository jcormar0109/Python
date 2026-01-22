import random;
keep = (True)
sum1 = 0
sum2 = 0

while (keep):
    print("Pulse para lanzar el dado. Pulse otra tecla e Intro para terminar: ")
    p1 = str(input("Jugador 1: "))

    if (p1 == ""):
        num1 = random.randint(1, 6)
        sum1 += num1
    else:
        keep = False
        break
    p2 = str(input("Jugador 2: "))

    if (p2 == ""):
        num2 = random.randint(1,6)
        sum2 += num2
        print("Jugador 1 - Tirada:", num1, "Suma:", sum1)
        print("Jugador 2 - Tirada:", num2, "Suma:", sum2)
    else:
        print("Jugador 1 - Tirada:", num1, "Suma:", sum1)
        print("Jugador 2 - Suma:", sum2)

    if (sum1 == 20):
        print("Ha ganado el jugador 1.")
        break
    elif (sum2 == 20):
        print("Ha ganado el jugador 2.")
        break
    elif (sum1 > 20 and sum2 > 20):
        print("Nadie gana")
        break
    elif (sum1 > 20):
        print("Ha ganado el jugador 2.")
        break
    elif (sum2 > 20):
        print("Ha ganado el jugador 1.")
        break


print("Jugador 1 - Suma:",sum1)
print("Jugador 2 - Suma:",sum2)
