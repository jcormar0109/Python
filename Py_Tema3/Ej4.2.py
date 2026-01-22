def createArray(cont):
    for i in range(cont):
        numero = int(input(f"Dígame cuántas palabras tiene la lista {i+1}: "))
        if numero < 1:
            print("¡Imposible!")
        else:
            lista = []
            for j in range(numero):
                palabra = input(f"Dígame la palabra {j + 1}: ")
                lista += [palabra]
            print(f"La lista {i+1} es: {lista}")

cont = int(input("Generador de listas\n¿Cuantas listas quiere escribir?: "))
createArray(cont)
