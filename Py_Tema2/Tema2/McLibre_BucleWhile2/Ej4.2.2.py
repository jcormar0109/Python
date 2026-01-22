menor = float(input("Escriba un numero: "))

num1 = float(input(f"Escriba un numero mayor que {menor}: "))

while (menor < num1):
    num1 = float(input(f"Escriba otro numero mayor que {menor}: "))

    if (menor >= num1):
        break

print(f"{num1} no es mayor que {menor}")

