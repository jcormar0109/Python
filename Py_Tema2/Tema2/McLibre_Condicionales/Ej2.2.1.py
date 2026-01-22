num1 = int(input("Ingresa el dividiendo: "))
num2 = int(input("Ingresa el divisor: "))
cociente = int(num1 / num2)
resto = num1 % num2

if (num1 % num2 == 0):
    print("La division es exacta. Cociente",cociente)
else:
    print("La division no es exacta. Cociente:",cociente,"Resto:",resto)

