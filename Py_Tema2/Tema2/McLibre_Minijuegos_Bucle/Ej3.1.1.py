import random

dadoUno = int(random.randint(1,6))
dadoDos = int(random.randint(1,6))

print ("Alberto ha sacado un",dadoUno,"\nBarbara ha sacado un",dadoDos)

if (dadoUno > dadoDos):
    print("Ha ganado Alberto")
elif (dadoUno < dadoDos):
    print("Ha ganado Barbara")
else:
    print("Empate")

