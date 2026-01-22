import random;
keep = True
print("TRAGAPERRAS\nEn cada tirada, se le cobrara una moneda")
money = int(input("¿Con cuantas monedas quiere empezar?: "))
ini = money
print("Empieza la partida con",money,"moneda(s).")
while (keep):
    if (money == 0):
        break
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

print("Ha acabado la partida con",money,"moneda(s).")
if (money > ini):
    print("Ha ganado",(money-ini),"moneda(s).")
elif (money < ini):
    print("Ha perdido",(ini-money),"moneda(s).")
else:
    print("No ha perdido ni ganado monedas")