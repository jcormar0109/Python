max = int(input("¿Cuanto quieres ahorrar? "))
ahorrado = 0
seguir = True

while (seguir):
    dinero = input("¿Cuanto quieres meter en la hucha? ")
    ahorrado += int(dinero)

    if(ahorrado >= max):
        print("Objetivo conseguido, has ahorrado",ahorrado)
        seguir = False