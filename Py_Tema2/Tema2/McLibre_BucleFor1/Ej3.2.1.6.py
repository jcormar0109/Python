cant = int(input("Ingresa cantidad de numeros a introducir "))
cont = [0,0]
if (cant < 0):
    print("Imposible")
else:
    for i in range(cant):
        num1 = (int(input(f"Ingresa el numero {i+1} ")))
        if (num1 % 2 == 0):
            cont[0] += 1
        else:
            cont[1] += 1

print("Ha escrito",cont[0],"numeros pares y",cont[1],"numeros impares ")