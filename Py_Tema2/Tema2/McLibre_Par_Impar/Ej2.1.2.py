num1 = int(input("Ingresa un numero par: "))

if (num1 % 2) == 0:
    num2 = int(input("Ingresa otro numero impar: "))
    if (num2 % 2) != 0:
        print("Gracias por su colaboracion!")
    else:
        print("No ha escrito un numero impar")
else:
    print("No ha escrito un numero par")