num1 = int(input("Escriba un numero mayor que 1: "))
salida = ""

while (num1 < 2):
    num1 = int(input("El numero no es mayor que 1. Escriba un numero mayor que 1: "))
divisor = 2
while num1 > 1:
    while num1 % divisor == 0:
        salida += f"{divisor} "
        num1 /= divisor
    divisor += 1

print("Descomposicion en factores primos:",salida)