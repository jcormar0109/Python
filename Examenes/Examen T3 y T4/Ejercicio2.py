#Hecho por Javier Cordero Martin
sum = 0
nTotal = 0

def dividir(a,b):
        return round((a/b),2)

def checkNumber(n):

    if (n<=0):
        raise ValueError
    else:
        return True

while True:
    try:
        n = input("Introduce un número entero (introduce FIN si quieres salir): ")

        if (n == "FIN"):
            print("Finalizando...")
            break;
        else:
            n = int(n)

            if checkNumber(n):
                sum += int(n)
                nTotal += 1

    except ValueError:
        print("Error, el valor tiene que ser un número mayor que 0 (positivo y distinto de 0)")

try:
    print("Cantidad de numeros:", nTotal)
    print("Suma:", sum)
    print("Media:", dividir(sum,nTotal))
except ZeroDivisionError:
    print("Error, no se puede dividir por 0")
