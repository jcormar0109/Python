def checkLeapYear(year):
    if year % 400 == 0 or (year % 100 != 0 and year % 4 == 0):
        return True
    else:
        return False

print("COMPROBADOR DE AÑOS BISIESTOS")
fecha = int(input("Escriba un año y le diré si es bisiesto: "))

if(checkLeapYear(fecha)):
    print(f"El año {fecha} es un año bisiesto.")
else:
    print(f"El año {fecha} no es un año bisiesto.")
