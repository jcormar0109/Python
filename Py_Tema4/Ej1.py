try:
    resultado = 10/0
    print("El resultado es: ", resultado)
except ZeroDivisionError:
    print("Error: División por cero no permitida.")
