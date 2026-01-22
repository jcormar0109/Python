import math

print("ECUACION: A X^2 + B X + C = 0")
a = float(input("Introduce el valor de A: "))
b = float(input("Introduce el valor de B: "))
c = float(input("Introduce el valor de C: "))

if (b < 0 and b == c):
    print("Sin solucion real")
elif (a == b and b == 0 and c!=0):
    print("Sin solucion real")
elif (a == 0 and b == 0 and c==0):
    print("Todos los numeros son solucion")
elif (a > b and b < c ):
    xUno = (-b + math.sqrt(b ** 2 -( 4 * a * c))) / (2 * a)
    xDos = (-b - math.sqrt(b ** 2 -( 4 * a * c))) / (2 * a)
    print("La ecuacion tiene dos soluciones:",xUno,"y",xDos)
elif(a < b and b > c ):
    xUno = (-b + math.sqrt(b ** 2 -( 4 * a * c))) / (2 * a)
    print("La ecuacion tiene una solucion:",xUno)
elif(a < b and b > c):
    xDos = (-b - math.sqrt(b ** 2 -( 4 * a * c))) / (2 * a)
    print("La ecuacion tiene una solucion:",xDos)
elif(a == 0 and b == c):
    print("Sin solucion")