cant = int(input("Ingresa cantidad de numeros a introducir "))

if (cant < 0):
    print("Imposible")
else:
    ini = int(input("Ingresa un nuero "))

    for i in range(cant-1):
        num1 = (int(input(f"Ingresa otro numero mayor que {ini}: " )))
        if (num1 < ini):
            i -= 1
            print(num1,"no es mayor que",ini)