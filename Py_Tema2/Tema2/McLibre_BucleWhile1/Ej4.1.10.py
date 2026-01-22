continuar = True;
cont = 0
contra1 = input("Escriba su contraseña ")
while continuar:
    contra2 = input("Escriba de nuevo su contraseña ")

    if contra1 == contra2:
        continuar = False
        print("Contraseña confirmada")
    else:
        print("Las contraseñas no coinciden, intentalo de nuevo")
        cont += 1

    if cont >= 3:
        print("Lo siento, no ha confimado la contrasña")
        continuar = False