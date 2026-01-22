def aparecer(palabra, lista):
    cont = 0

    for elemento in lista:
        if elemento == palabra:
            cont+=1

    return cont

def crearLista():
    try:
        cant = int(input("Dime cuantas palabras tiene la lista: "))
        palabras = []

        if cant<=0:
            raise ValueError

        for i in range(cant):
            palabra = input(f"Ingrese la palabra {i+1}: ")

            palabras.append(palabra)

        return palabras

    except ValueError:
        print("Imposible")

def sustituir(palabra, palabra2, lista):
    for i in range(len(lista)):
        if lista[i] == palabra:
            lista[i] = palabra2

try:
    palabras = crearLista()

    print("La lista creada es: ", palabras)
    palabra = input("Susituir la palabra: ")
    palabra2 = input("Por la palabra: ")
    cant = aparecer(palabra, palabras)

    if (cant == 0):
        print("La palabra no existe en la lista")
    else:
        sustituir(palabra, palabra2, palabras)
        print("La lista ahora es",palabras)

except ValueError:
    print("Imposible")