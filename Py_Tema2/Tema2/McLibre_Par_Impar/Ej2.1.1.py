num1 = int(input("Ingresa un numero par: "))
num2 = int(input("Ingresa otro numero impar: "))

if (num1 % 2) != 0 or (num2 % 2) == 0:
    print("Uno o mas valores que ha escrito no son correctos\nEjecuta el programa para volver a intentarlo")

if (num1 % 2) == 0 and (num2 % 2) != 0:
    print("Gracias por su colaboracion!")