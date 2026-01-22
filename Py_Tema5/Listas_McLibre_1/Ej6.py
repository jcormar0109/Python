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

def createReverseArr(arr):
    reverseArr = []
    for i in reversed(arr):
        reverseArr.append(i)

    return reverseArr

try:
    words = createArr()
    print("La lista creada es:",words)
    wordsReversed = createReverseArr(words)
    print("La lista inversa es", wordsReversed)
except IndexError:
    print("Imposible")
