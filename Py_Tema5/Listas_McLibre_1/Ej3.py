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

def replaceWord(arr, word1, word2):
    if (word1 in arr):
        for i in range(len(arr)):
            if (arr[i] == word1):
                arr[i] = word2
        return True
    else:
        return False

try:
    words = createArr()
    print("La lista creada es:",words)
    word1 = input("Sustituir la palabra: ")
    word2 = input("por la palabra: ")
    if (replaceWord(words,word1,word2)):
        print("La lista ahora es: ",words)
    else:
        print("Error: No se ha encontrado la palabra en la lista")

except IndexError:
    print("Imposible")
