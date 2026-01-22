num1 = int(input("Ingresa un numero par: "))
bien = True

if (num1 % 2) != 0:
        print("No ha escrito un numero par")
        bien = False

num2 = int(input("Ingresa otro numero impar: "))

if (num2 % 2) == 0:
    print("No ha escrito un numero impar")
    bien = False

if (bien):
    print("Gracias por su colaboracion!")
else:
    print("Ejecute el programa para volver a intentarlo")
