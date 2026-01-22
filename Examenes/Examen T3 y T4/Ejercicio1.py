#Hecho por Javier Cordero Martin
def area_cuadrado(a,b):
    return a*b;

def perimetro_cuadrado(a):
    return 4*a;

def area_rectangulo(a,b):
    return a*b;

def perimetro_rectangulo(a,b):
    return (2*a) + (2*b);

def area_triangulo(a,b):
    return (a*b)/2;

def checkNum(n):

    if (n<=0): raise ValueError
    else: return True

while True:
    try:
        choice = int(input("\nElige una opcion: \n1.Area cuadrado \n2.Perimetro cuadrado \n3.Area rectangulo \n4.Perimetro rectangulo \n5.Area triangulo \n6.Salir \n"))

        if (choice == 1):
            a = int(input("Introduce el valor de uno de los lados: "))
            b = a

            if checkNum(a): print("El área es:",area_cuadrado(a,b))

        elif (choice == 2):
            a = int(input("Introduce el valor de uno de los lados: "))

            if checkNum(a): print("El perímetro es:",perimetro_cuadrado(a))

        elif (choice == 3):
            a = int(input("Introduce el valor de la base: "))
            b = int(input("introduce el valor de la altura: "))

            if (checkNum(a) and checkNum(b)): print("El área es:",area_rectangulo(a,b))

        elif(choice == 4):
            a = int(input("Introduce el valor de la base: "))
            b = int(input("introduce el valor de la altura: "))

            if (checkNum(a) and checkNum(b)): print("El perímetro es:",perimetro_rectangulo(a,b))

        elif(choice == 5):
            a = int(input("Introduce el valor de la base: "))
            b = int(input("introduce el valor de la altura: "))

            if (checkNum(a) and checkNum(b)): print("El área es:",area_triangulo(a,b))

        elif (choice == 6):
            print("Saliendo...")
            break

        else:
            raise ValueError

    except ValueError:
        print("Error, uno de los valores no es correcto")



