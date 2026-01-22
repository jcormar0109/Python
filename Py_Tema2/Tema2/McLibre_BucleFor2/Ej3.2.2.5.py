import random;
num1 = random.randint(11,99)
num2 = random.randint(11,99)
correcta = num1 * num2;

cont = int(input("Numero de preguntas: "))

for i in range(cont):
    resultado = int(input(f"Cuanto es {num1} x {num2}?: "))
    porcentaje = abs(resultado - (correcta)) / (correcta) * 100

    if (resultado == (correcta)):
        print("El resultado es correcto")
    elif (porcentaje <= 10):
        print("Ha fallado por menos del 10%, la respuesta correcta era",correcta)
    elif (porcentaje > 10 and porcentaje < 30):
        print("Ha fallado por menos del 30%, la respuesta correcta era",correcta)
    elif (porcentaje > 30):
        print("Ha fallado por mas del 30%, la respuesta correcta era", correcta)
