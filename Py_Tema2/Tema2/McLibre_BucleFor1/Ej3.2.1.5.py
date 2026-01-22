cant = int(input("Ingresa cantidad de numeros a introducir "))
cont = 0
if (cant < 0):
    print("Imposible")
else:
    for i in range(cant):
        num1 = (int(input(f"Ingresa el numero {i+1} ")))
        if (num1 < 0):
            cont +=1

print("Ha escrito",cont,"numeros negativos")