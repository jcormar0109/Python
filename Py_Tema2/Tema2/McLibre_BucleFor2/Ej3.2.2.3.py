import random;
cant = int(input("Ingrese cantidad de preguntas "))
bien = 0

for i in range(cant):
    num1 = random.randint(1,10)
    num2 = random.randint(1,10)

    resultado = int(input(f"Cuanto es {num1} x {num2}?: "))

    if (resultado == (num1 * num2)):
        print("El resultado es correcto")
        bien += 1
    else:
        print("El resultado no es correcto")

print("Has contestado correctamente",bien,"preguntas\nTienes una nota de",float(bien/cant*10))

if (bien/cant*10 >= 9):
    print("Enhorabuena")