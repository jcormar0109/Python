anyo = int(input("Introduce un año para calcular si es bisiesto: "))

if (anyo % 4 == 0 and anyo % 100 != 0):
    print("El año",anyo,"es bisiesto porque es multiplo de 4 sin ser multiplo de 100")
elif (anyo % 400 == 0):
    print("El año",anyo,"es bisiesto porque es multiplo de 400")
elif (anyo % 100 == 0 and anyo % 400 != 0):
    print("El año",anyo,"no es bisiesto porque es multiplo de 100 y no de 400")
else:
    print("El año", anyo, "no es bisiesto")