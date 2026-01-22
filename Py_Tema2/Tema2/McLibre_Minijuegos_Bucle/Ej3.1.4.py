import random

cartasP1 = [0,0,0]
cartasP2 = [0,0,0]

def sacarCartas(array):
    suma = 0
    
    for i in range(0,len(array)):
        array[i] = random.randint(1,10)
        suma += array[i]
    
    return suma

sum1 = sacarCartas(cartasP1)
sum2 = sacarCartas(cartasP2)

print("Gloria ha sacado un",cartasP1[0],"un",cartasP1[1],"y un",cartasP1[2])
print("Hector ha sacado un",cartasP2[0],"un",cartasP2[1],"y un",cartasP2[2])

if (sum1 > 15 and sum2 <= 15):
    print("Ha ganado Hector")

elif(sum1 <= 15 and sum2 > 15):
    print("Ha ganado Gloria")

elif (sum1 == sum2):
    print("Empate")

elif (sum1 > sum2 and sum1 <= 15 and sum2 <= 15):
    print ("Ha ganado Gloria")
    
elif (sum1 < sum2 and sum1 <= 15 and sum2 <= 15):
    print ("Ha ganado Hector")

else:
    print("Nadie ha ganado")