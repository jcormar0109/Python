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

try:
    palabras = crearLista()

    print("La lista creada es: ", palabras)
    palabra = input("Ingrese la palabra a buscar: ")
    cant = aparecer(palabra, palabras)
    print(f"La palabra {palabra} aparece {cant} veces en la lista")
except ValueError:
    print("Imposible")
