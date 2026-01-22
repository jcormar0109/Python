def createArr():
    cant = int(input("Dígame cuántas palabras tiene la lista: "))
    palabras = []
    if (cant <= 0):
        raise IndexError
    else:
        for i in range(cant):
            palabra = input(f"Dígame la palabra {i+1}: ")
            palabras.append(palabra)
        return palabras

try:
    palabras = createArr()
    print("La lista creada es:",palabras)
except IndexError:
    print("Imposible")
