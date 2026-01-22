seguir = True
total = int(0)

while seguir:
    num = input("Ingresa un numero (fin para salir): ")

    if num == "fin":
        seguir = False
    else:
        total = total + int(num)

print("La cantidad total es",total)