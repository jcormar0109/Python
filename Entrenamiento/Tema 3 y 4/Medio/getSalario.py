def getSalario(horas, tarifa):

        if (horas <=40):
            return f"Tu salario es de: {tarifa}"
        else:
            return f"Tu salario es de: {tarifa*1.5}"
try:
    tarifa = int(input("Introduce tu salario base: "))
    horas = int(input("Introduce las horas que trabajas: "))

    if (tarifa < 0 or horas < 0):
        raise ValueError("El salario base o las horas no puede ser menor que 0")

except ValueError as e:

    if e != "El salario base o las horas no puede ser menor que 0":
        print("El tipo de dato introduco es incorrecto")
    else:
        print(e)

else:
        print(getSalario(horas,tarifa))
