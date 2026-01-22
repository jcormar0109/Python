import random

dadoUnoP1 = int(random.randint(1,6))
dadoDosP1 = int(random.randint(1,6))
dadoUnoP2 = int(random.randint(1,6))
dadoDosP2 = int(random.randint(1,6))

totalP1 = dadoUnoP1 + dadoDosP1
totalP2 = dadoUnoP2 + dadoDosP2

def calcularMayor(num1, num2):
    if (num1 > num2):
        return num1
    
    else:
        return num2

def calcularMenor(num1, num2):
    if (num1 < num2):
        return num1
    
    else:
        return num2
    
mayorUno = calcularMayor(dadoUnoP1,dadoDosP1)
mayorDos = calcularMayor(dadoUnoP2,dadoDosP2)
MenorUno = calcularMenor(dadoUnoP1,dadoDosP1)
MenorDos = calcularMenor(dadoUnoP2,dadoDosP2)


print ("Elena ha sacado un",dadoUnoP1,"y un",dadoDosP1,"\nFernando ha sacado un",dadoUnoP2,"y un",dadoDosP2)

if (mayorUno > mayorDos):
    print("Ha ganado Elena")

elif (mayorDos > mayorUno): 
    print("Ha ganado Fernando")

elif (mayorUno == mayorDos):
    
    if (MenorUno > MenorDos):
        print("Ha ganado Elena")
    
    elif (MenorDos > MenorUno): 
        print("Ha ganado Fernando")
    
    else:
        print("Empate")



