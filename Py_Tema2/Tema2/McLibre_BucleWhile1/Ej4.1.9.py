max = int(input("¿Cuanto quieres ahorrar? "))
ahorrado = 0
seguir = True

while (seguir):
    dinero = input("¿Cuanto quieres meter en la hucha? ")
    if (int(dinero) < 0):
        print("Por favor, escriba una cantidad positiva")
    else:
        ahorrado += int(dinero)

    if(ahorrado >= max):
        print("Objetivo conseguido, has ahorrado",ahorrado)
        seguir = False