num1 = int(input("Ingresa un numero: "))
num2 = int(input("Ingresa otro numero: "))
mayor = 0
menor = 0
seguir = True
while (seguir == True):
    if  (num1 < 0 or num2 < 0):
        print("Lo siento, este programa no admite valores negativos")
        break
    elif(num1 >= num2):
        mayor = num1
        menor = num2
    else:
        mayor = num2
        menor = num1

    if (mayor % menor == 0):
        print(mayor,"es múltiplo de",menor)
        break
    else:
        print(mayor, "no es múltiplo de", menor)
        break

