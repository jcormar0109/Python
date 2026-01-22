num1 = float(input("Ingresa un numero: "))
num2 = float(input("Ingresa otro numero: "))
num3 = float(input("Ingresa un numero mas: "))

if num1 == num2 and num1 == num3:
    print("Ha escrito 3 veces el mismo numero")
elif (num1 != num2 and num2 == num3) or (num1 == num3 and num2 != num1):
    print("Ha escrito 2 veces el mismo numero")
else:
    print("Los tres numeros que ha escrito son distintos")
