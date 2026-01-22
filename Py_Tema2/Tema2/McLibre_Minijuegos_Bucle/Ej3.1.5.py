import random

def sacar():
    jugado = random.randrange(1,4)

    if ( jugado == 1 ):
        return "Piedra"
    elif ( jugado == 2 ):
        return "Papel"
    else:
        return "Tijera"
    
jugadoP1 = sacar()
jugadoP2 = sacar()

print("Ines ha jugado",jugadoP1,"\nJuan ha jugado",jugadoP2)

if (jugadoP1 == "Piedra"):
    if (jugadoP2 == "Piedra"):
        print("Han empatado")
    elif (jugadoP2 == "Papel"):
        print("Juan ha ganado")
    elif (jugadoP2 == "Tijera"):
        print("Ines ha ganado")

elif (jugadoP1 == "Papel"):
    if (jugadoP2 == "Piedra"):
        print("Ines ha ganado")
    elif (jugadoP2 == "Papel"):
        print("Han empatado")
    elif (jugadoP2 == "Tijera"):
        print("Juan ha ganado")

elif (jugadoP1 == "Tijera"):
    if (jugadoP2 == "Piedra"):
        print("Juan ha ganado")
    elif (jugadoP2 == "Papel"):
        print("Ines ha ganado")
    elif (jugadoP2 == "Tijera"):
        print("Han empatado")