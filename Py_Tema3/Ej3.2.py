def checkLeapYear(year):
    if year % 400 == 0 or (year % 100 != 0 and year % 4 == 0):
        return True
    else:
        return False

def countLeapYears (min,max):
    cont = 0
    leapYears = 0
    for i in range(min, max):
        if (checkLeapYear(i)):
            cont += 1
            leapYears += 1
        else:
            cont += 1
    print(f"De {min} a {max} hay {cont} años, {leapYears} de ellos bisiesto")

print("COMPROBADOR DE AÑOS BISIESTOS")
cont = 0
leapYears = 0
min = int(input("Escriba un año: "))
max = int(input(f"Escriba un año posterior a {min}: "))
while min > max:
    max = int(input(f"{max} no es mayor que {min}. Intentelo de nuevo: "))

countLeapYears(min,max)


