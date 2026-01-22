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

def eliminar(palabra, lista):
    for i in lista:
        if i == palabra:
            lista.remove(palabra)

try:
    palabras = crearLista()

    print("La lista creada es: ", palabras)
    palabra = input("Eliminar la palabra: ")
    cant = aparecer(palabra, palabras)

    if (cant == 0):
        print("La palabra no existe en la lista")
    else:
        eliminar(palabra, palabras)
        print("La lista ahora es",palabras)

except ValueError:
    print("Imposible")