num1 = int(input("Ingresa un numero: "))
num2 = int(input("Ingresa otro numero mayor o igual "))

if (num2 < num1):
    print("Le he pedido un numero mayor o igual ")
else:
    for i in range(num1,num2+1):
        if (i % 2 == 0):
            print("El numero",i,"es par")
        else:
            print("El numero",i,"es impar")