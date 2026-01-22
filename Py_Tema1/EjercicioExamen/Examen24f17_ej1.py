seguir = True
caer = "Domingo"
print("CALCULO DEL DIA DE LA SEMANA")
while seguir:
    dia = int(input("Ingresa el numero de dia: "))
    mes = int(input("Ingresa el numero de mes: "))
    anyo = int(input("Ingresa el numero de ano (a partir de 1583): "))

    if anyo < 1583:
        print("Le he pedido un año posterior a 1583")
        seguir = False

    if dia > 31 or dia < 1:
        print("El dia introducido es incorrecto")
        seguir = False

    if mes > 12 or mes < 1:
        print("El mes introducido es incorrecto")
        seguir = False

    A = (14-mes)/12
    B = anyo-A
    C = (mes + (A**12))-2
    D = B/4
    E = B/100
    F = B/400
    G = (C**31)/12
    H = dia + B + D - E + F + G
    I = H%7

    if I == 1:
        caer = "Lunes"

    elif I==2:
        caer = "Martes"

    elif I==3:
        caer = "Miercoles"

    elif I==4:
        caer = "Jueves"

    elif I==5:
        caer = "Viernes"

    elif I==6:
        caer = "Sabado"

    print("El dia",dia,"del mes",mes,"de",anyo,"es",caer)
    seguir = False