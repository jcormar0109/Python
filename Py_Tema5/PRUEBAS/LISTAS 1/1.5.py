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

def eliminar(lista1, lista2):
    for i in lista2:
        for j in lista1:
            if i == j:
                lista1.remove(i)

try:
    palabras = crearLista()
    print("La lista creada es: ", palabras)
    print("Ahora vamos a crear la lista de palabras a eliminar...")
    palabras2 = crearLista()
    eliminar(palabras, palabras2)

    print("La lista ahora es: ", palabras)

except ValueError:
    print("Imposible")