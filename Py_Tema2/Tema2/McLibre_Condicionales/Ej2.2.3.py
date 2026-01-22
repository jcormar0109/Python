num1 = float(input("Ingresa un numero: "))
num2 = float(input("Ingresa otro numero: "))

if  (num1 > num2):
    print("Menor:",num2,"Mayor:",num1)
elif (num2 > num1):
    print("Menor:",num1,"Mayor:",num2)
else:
    print("Los numeros son iguales")