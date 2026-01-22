def convertTemp(celsius, farenheit=True):
    if farenheit:
        return round(celsius * 9/5 + 32,2),"grados farenheit"
    else:
        return round((celsius - 32) *5/9,2), "grados celsius"

grade = int(input("Introduce la canctidad: "))

try:
    choice = input("Quieres convertir a celsius (c) o a farenheit (f)?: ")

    if (choice.lower != "c" and choice.lower != "f"):
        raise ValueError("Solo se puede convertir a celsius o farenheits")
    else:
        print(convertTemp(grade, False))

except ValueError as e:
    print(e)

