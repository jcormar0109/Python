menor = int(input("Escriba un numero: "))

num1 = int(input(f"Escriba un numero mayor que {menor}: "))

while (menor >= num1):
    num1 = int(input(f"{num1} no es mayor que {menor}. Escriba un numero mayor que {menor}: "))

    if (menor < num1):
        break

print("Los numeros escritos son",menor,"y",num1)

