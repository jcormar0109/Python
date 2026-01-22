continuar = True;
while continuar:
    contra1 = input("Escriba su contraseña ")
    contra2 = input("Escriba de nuevo su contraseña ")

    if contra1 == contra2:
        continuar = False
        print("Contraseña confirmada")
    else:
        print("Las contraseñas no coinciden, intentalo de nuevo")