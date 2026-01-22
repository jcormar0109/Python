import random

dadoUnoP1 = int(random.randint(1,6))
dadoDosP1 = int(random.randint(1,6))
dadoUnoP2 = int(random.randint(1,6))
dadoDosP2 = int(random.randint(1,6))

totalP1 = dadoUnoP1 + dadoDosP1
totalP2 = dadoUnoP2 + dadoDosP2

print ("Camen ha sacado un",dadoUnoP1,"y un",dadoDosP1,"\nDavid ha sacado un",dadoUnoP2,"y un",dadoDosP2)

if (totalP1 > totalP2):
    print("Ha ganado Carmen")
elif (totalP1 < totalP2):
    print("Ha ganado David")
else:
    print("Empate")