def removeWords(array):
    for i in array:
        for j in range(len(list1)-1,-1,-1):
            if (list1[j] == i):
                del list1[j]
    print("La lista ahora es",list1)

def createWordsToRemoveArray(cont):
    removeList = []
    for i in range(cont):
        word = input(f"Dígame la palabra {i + 1}: ")
        removeList.append(word)
    print("La lista de palabras a eliminar es: ",removeList)
    removeWords(removeList)

def createArray(cont):
    for i in range(cont):
        word = input(f"Dígame la palabra {i + 1}: ")
        list1.append(word)
    print("La lista creada es",list1)
    
    cont2 = int(input("\nDigame cuantas palabras tiene la lista de palabras a eliminar: "))
    createWordsToRemoveArray(cont2)
        
list1 = []
cont = int(input("¿Cuantas palabras tiene la lista?: "))
createArray(cont)
