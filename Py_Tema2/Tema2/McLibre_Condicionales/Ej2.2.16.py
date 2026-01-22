distanciaCm = int(input("Distancia en centimetros: "))
guardado = distanciaCm

if distanciaCm == 0:
    print("Escriba una distancia mayor que 0")
else:
    distanciakm = int(distanciaCm / 100000)
    distanciaM = int((distanciaCm - distanciakm * 100000) / 100)
    distanciaCm = distanciaCm - distanciakm * 100000 - distanciaM * 100

    resultado = f"{guardado} centimetros son "
    if distanciakm > 0 and distanciaCm > 0:
        resultado += f"{distanciakm} km, "
    elif distanciakm > 0 and (distanciaCm <= 0):
        resultado += f"{distanciakm} km y "
    if distanciaM > 0 and distanciaCm <= 0:
        resultado += f"{distanciaM} m"
    elif distanciaM > 0 and distanciaCm > 0:
        resultado += f"{distanciaM} m y "
    if distanciaCm > 0:
        resultado += f"{distanciaCm} cm"

print(resultado)