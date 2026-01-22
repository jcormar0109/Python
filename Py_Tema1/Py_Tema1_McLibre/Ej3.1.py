distancia = int(input("Introduce una distancia en pies "))
pulg = int(input("Introduce una cantidad de pulgadas "))
pulgadas = distancia * 12 + pulg
centrimetros = (pulgadas * 2.54)
print(distancia, "pies y", pulg, "pulgadas son", centrimetros, "cm")