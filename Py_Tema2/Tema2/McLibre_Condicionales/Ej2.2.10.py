print("ECUACION: A X + B = 0")
a = float(input("Introduce el valor de A: "))
b = float(input("Introduce el valor de B: "))

if (a == 0 and b != 0):
    print("La ecuacion no tiene solucion")
elif (a != 0):
    x = -b / a
    print("La ecuacion tiene una solucion: ",x)
else:
    print("Todos los numeros son solucion")


