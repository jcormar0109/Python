cant = int(input("Ingresa un numero mayor que 0 "))
factorial = 1;
if (cant < 0):
    print("Le he pedido un numero mayor que 0")
else:
    for i in range(1,cant+1):
        factorial *= i;

print("El factorial de",cant,"es",factorial)