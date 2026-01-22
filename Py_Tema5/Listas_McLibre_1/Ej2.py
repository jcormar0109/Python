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

def searchWord(arr, word):
    count = 0
    for i in range (len(arr)):
        if (arr[i] == word):
            count +=1
    return count

try:
    words = createArr()
    print("La lista creada es:",words)
    word = input("Dígame la palabra a buscar: ")
    if (searchWord(words,word) > 1):
        print("La palabra",word,"aparece",searchWord(words,word),"veces en la lista")
    elif (searchWord(words,word) == 0):
        print("La palabra",word,"no aparece en la lista")
    else:
        print("La palabra",word,"aparece una vez en la lista")

except IndexError:
    print("Imposible")
