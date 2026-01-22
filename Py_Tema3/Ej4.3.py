def createArray(cont):
    listas = []
    for i in range(cont):
        numero = int(input(f"Dígame cuántas palabras tiene la lista {i+1}: "))
        if numero < 1:
            print("¡Imposible!")
        else:
            lista = []
            for j in range(numero):
                palabra = input(f"Dígame la palabra {j + 1}: ")
                lista += [palabra]
                for k in range(cont):
                    if listas.count(lista) == 0:
                        listas += [lista]  
    
    for i in range (len(listas)):
        print(f"La lista {i+1} es: {listas[i]}")

cont = int(input("Generador de listas\n¿Cuantas listas quiere escribir?: "))
createArray(cont)
