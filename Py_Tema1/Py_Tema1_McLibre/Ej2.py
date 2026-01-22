peso = int(input("Ingresa la peso: "))
altura = float(input("Ingresa la altura: "))
imc = (peso / (altura * altura))
print("El imc es: " + "{0:.2f}".format(imc))