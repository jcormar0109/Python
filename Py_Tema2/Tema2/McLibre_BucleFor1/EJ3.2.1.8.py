cant = int(input("Ingresa cantidad de numeros a introducir "))
sum = 0
if (cant < 0):
    print("Imposible")
else:
    for i in range(cant):
        num1 = (float(input(f"Ingresa el numero {i+1} ")))
        sum += num1

print("La suma de los numeros escritos es",sum)