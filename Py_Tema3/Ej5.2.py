def checkWord(word,array):
    
    for i in range (len(array)):
        
        if (word == array[i]):
            return True
        else:
            continue
    

def removeWords(array):
    
    for i in array:
        
        for j in range(len(list1)-1,-1,-1):
            
            if (list1[j] == i):
                del list1[j]
    print("Las listas tras borrar en la 1 los elementos de la 2 son:\n",list1,"\n",array)

def createWordsToRemoveArray(cont):
    removeList = []
    
    for i in range(cont):
        word = input(f"Dígame la palabra {i + 1}: ")
        removeList.append(word)
    list2 = removeList
    print("La listas creadas inicialmente son:\n",list1,"\n",list2)
    removeWords(list2)

def createArray(cont):
    
    for i in range(cont):
        word = input(f"Dígame la palabra {i + 1}: ")
        
        if (checkWord(word, list1) != True):
            list1.append(word)
        else:
            while(checkWord(word, list1)):
                word = input(f"{word} ya esta en la lista. Dígame la palabra {i + 1}: ")
            list1.append(word)
    print("La lista creada es",list1)
    
    cont2 = int(input("\nDigame cuantas palabras tiene la lista 2: "))
    createWordsToRemoveArray(cont2)
        
list1 = []
list2 = []
cont = int(input("¿Cuantas palabras tiene la lista?: "))
createArray(cont)
