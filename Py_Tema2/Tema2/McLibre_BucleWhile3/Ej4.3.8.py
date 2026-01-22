import random;
keep = True
money = 1
print("Empieza la partida con",money,"moneda.")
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

    if (cont == 2):
        money += 2
        print("Has ganado 2 mondedas. Ahora tiene",money,"moneda(s).")
    elif (cont == 3):
        money += 5
        print("Has ganado 5 mondedas. Ahora tiene",money,"moneda(s).")
    else:
        money -= 1
        print("No ha ganado nada, ahora tiene",money,"moneda(s).")
    scan = input("Pulse Intro para volver a jugar. Pulse otra tecla e Intro para terminar: ")
    if (scan != ""):
        keep = False

print("Programa finalizado con exito.")