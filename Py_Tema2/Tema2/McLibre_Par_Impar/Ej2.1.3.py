num1 = int(input("Ingresa un numero par: "))
num2 = int(input("Ingresa un numero impar: "))

if (num1 % 2) == 0 and (num2 % 2) != 0:
    print("Gracias por su colaboracion!")
elif (num1 % 2) != 0:
    print("No ha escrito un numero par")
    
if (num2 % 2) == 0:
    print("No ha escrito un numero impar")