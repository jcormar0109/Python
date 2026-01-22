def checkWord(word, array):
    for i in range(len(array)):
        if word == array[i]:
            return True
    return False


def removeWords(array1, array2):
    for i in array2:
        for j in range(len(array1) - 1, -1, -1):
            if array1[j] == i:
                del array1[j]


def createArray(cont):
    list2 = []
    for i in range(cont):
        word = input(f"Dígame la palabra {i + 1}: ").strip()
        if not checkWord(word, list2):
            list2.append(word)
        else:
            while checkWord(word, list2):
                word = input(f"{word} ya está en la lista. Dígame otra palabra: ").strip()
            list2.append(word)
    return list2


print("Generador de listas")
num_lists = int(input("¿Cuántas listas quiere escribir? "))

list1 = []

for i in range(num_lists):
    print(f"\nDígame cuántas palabras tiene la lista {i + 1}: ", end="")
    cont = int(input())
    newList = createArray(cont)
    list1.append(newList)

print("\nLas listas creadas inicialmente son:")
for l in list1:
    print(l)


for i in range(len(list1) - 1):
    for j in range(i + 1, len(list1)):
        removeWords(list1[i], list1[j])

print("\nLas listas tras borrar en cada lista las palabras de listas posteriores:")
for l in list1:
    print(l)
