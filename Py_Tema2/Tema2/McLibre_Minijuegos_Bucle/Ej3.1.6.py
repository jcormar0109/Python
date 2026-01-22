import random

posibilidades = ["Piedra","Papel","Tijera"]
    
jugadoP1 = random.choice(posibilidades)
jugadoP2 = random.choice(posibilidades)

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