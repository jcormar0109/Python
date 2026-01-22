num1 = int(input("Escriba un numero par: "))
seguir = "s"
cant = 0
apoyo = 0

while (seguir.lower() == "s"):
    if (cant >= 1):
        num1 = int(input("Escriba un numero par: "))

    if (num1 % 2) != 0:
        num1 = int(input(f"{num1} no es un numero par Intentelo de nuevo: "))
        apoyo = cant
        cant = 0
    else:
        if (cant == 0):
            cant = apoyo
        cant += 1
        seguir = input("Quiere escribir otro numero par? (S/N): ")

        while (seguir.lower() != "s" and seguir.lower() != "n"):
            seguir = input("Quiere escribir otro numero par? (S/N): ")

if (cant == 1):
    print("Ha escrito 1 numero par")
else:
    print("Ha escrito " + str(cant) + " numeros pares")