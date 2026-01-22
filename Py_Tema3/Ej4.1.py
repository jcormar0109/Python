def createArray():
    numero = int(input("Dígame cuántas palabras tiene la lista: "))
    if numero < 1:
        print("¡Imposible!")
    else:
        lista = []
        for i in range(numero):
            palabra = input(f"Dígame la palabra {i + 1}: ")
            lista += [palabra]
        return lista

array = createArray()
print(f"La lista creada es: {array}")