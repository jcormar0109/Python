num1 = int(input("Ingresa un numero mayor que 0 "))
divisores = []

if (num1 < 0):
    print("He pedido un numero positivo")
else:
    for i in range(1,num1+1):
        if (num1 % i == 0):
            divisores.append(i)

print("Los divisores de ",num1,"son",divisores)