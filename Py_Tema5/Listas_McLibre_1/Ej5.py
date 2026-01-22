def createArr():
    cant = int(input("Dígame cuántas palabras tiene la lista: "))
    words = []
    if (cant <= 0):
        raise IndexError
    else:
        for i in range(cant):
            word = input(f"Dígame la palabra {i+1}: ")
            words.append(word)
        return words

def removeWord(arr, word):
    for i in range (len(arr)):
        if (word in arr):
            arr.remove(word)

try:
    words = createArr()
    print("La lista creada es:",words)
    cont = int(input("Dígame cuántas palabras tiene la lista de palabras a eliminar: "))
    rmvWords = []
    for i in range (cont):
        word = input(f"Digame la palabra {i+1}: ")
        removeWord(words, word)
        rmvWords.append(word)
    print("La lista de palabras a eliminar es:",rmvWords)
    print("La lista ahora es:",words)


except IndexError:
    print("Imposible")
