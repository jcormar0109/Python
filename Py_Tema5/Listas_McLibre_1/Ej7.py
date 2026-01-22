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

def removeDuplicates(arr):
    finalArr = []

    for word in arr:

        if (word in finalArr):
            continue
        else:
            finalArr.append(word)

    return finalArr


try:
    words = createArr()
    print("La lista creada es:",words)
    finalArr = removeDuplicates(words)
    print("La lista sin duplicados es", finalArr)
except IndexError:
    print("Imposible")

