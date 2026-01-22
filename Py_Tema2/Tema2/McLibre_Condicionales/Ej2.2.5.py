anyoActual = int(input("Introduce el año actual: "))
anyo = int(input("Introduce un año: "))

if anyoActual == anyo:
    print("Son el mismo año")
elif ((anyo - anyoActual) == 1):
    print("Para llegar al año",anyo,"falta 1 año")
elif (anyoActual > anyo):
    print("Desde el año",anyo,"han pasado ",(anyoActual - anyo),"años")
else:
    print("Para el año",anyo,"quedan ",(anyo - anyoActual),"años")