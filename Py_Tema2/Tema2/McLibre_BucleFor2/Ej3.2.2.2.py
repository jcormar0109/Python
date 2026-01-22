import random;

cant = int(input("Ingrese cantidad de preguntas "))

for i in range(cant):
    num1 = random.randint(1,10)
    num2 = random.randint(1,10)

    resultado = int(input(f"Cuanto es {num1} x {num2}?: "))

    if (resultado == (num1 * num2)):
        print("El resultado es correcto")
    else:
        print("El resultado no es correcto")