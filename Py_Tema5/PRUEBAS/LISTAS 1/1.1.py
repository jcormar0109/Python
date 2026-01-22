try:
    cant = int(input("Dime cuantas palabras tiene la lista: "))
    palabras = []

    if cant<=0:
        raise ValueError

    for i in range(cant):
        palabra = input(f"Ingrese la palabra {i+1}: ")

        palabras.append(palabra)

    print("La lista creada es: ", palabras)
except ValueError:
    print("Imposible")