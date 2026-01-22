cant = int(input(f"Ingresa la cantidad de numeros positivos a escribir: "))
cont = 0

while (cant <= 0):
    cant = int(input("La cantidad debe ser mayor que 0, Intentalo de nuevo: "))

for i in range(cant):
    num1 = int(input(f"Ingresa un numero: "))
    if (num1 > 0):
        cont += 1

print("Ha escrito",cant,"numeros,",cont,"de elllos positivos")

