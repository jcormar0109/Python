num1 = int(input("Ingresa el dividiendo: "))
num2 = int(input("Ingresa el divisor: "))


if (num2 == 0):
    print("No se puede dividir por 0")
elif (num1 % num2 == 0):
    cociente = int(num1 / num2)
    print("La division es exacta. Cociente",cociente)
else:
    cociente = int(num1 / num2)
    resto = num1 % num2
    print("La division no es exacta. Cociente:",cociente,"Resto:",resto)
