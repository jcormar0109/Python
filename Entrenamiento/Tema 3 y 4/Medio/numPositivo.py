def numberType(n):
    if (n == 0):
        return "El número es cero"
    elif (n < 0):
        return "El número es negativo"
    elif(n > 0):
        return "El número es positivo"

try:
    n = int(input("Introduce un número: "))
    print(numberType(n))

except ValueError as e:
    print("El dato introducido es incorrecto")
