distanciaCm = int(input("Distancia en centimetros: "))
guardado = distanciaCm
continuar = True

while continuar:

    if (distanciaCm == 0):
        print("Escriba una distancia mayor que 0")
        break;

    if (distanciaCm < 100):
        print(guardado, "centimetros son", distanciaCm, "cm")
        break;

    elif (distanciaCm < 10000):
        distanciaM = int(distanciaCm / 100)
        distanciaCm = ((distanciaM * 100) - (distanciaCm)) * -1
        print(guardado, "centimetros son", distanciaM, "m", distanciaCm, "cm")
        break;
    else:
        distanciakm = int(distanciaCm / 100000)
        distanciaM = int(distanciaCm / 100)
        distanciaCm = ((distanciakm * 100000 + distanciaM * 100) - (distanciaCm)) * -1
        print(guardado, "centimetros son", distanciakm, "km", distanciaM, "m", distanciaCm, "cm")
        break;
