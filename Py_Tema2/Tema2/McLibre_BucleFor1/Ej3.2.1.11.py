cant = int(input("Ingresa cantidad de numeros a introducir "))
mayor = 0
menor = 0
sum = 0
cont = 0
if (cant < 0):
    print("Imposible")
else:
    for i in range(cant):
        num1 = (float(input(f"Ingresa el numero {i+1} ")))
        sum += num1
        cont += 1

        if (num1 > mayor):
            mayor = num1

        if (num1 < menor or menor == 0):
            menor = num1

print("El mayor numero es:", mayor)
print("El menor numero es:", menor)
print("La media de los numeros escritos es",sum/cont)