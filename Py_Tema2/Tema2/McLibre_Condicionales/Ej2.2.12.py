print("CALCULO DE AREAS\nElija una figura geometrica:\n a) Triangulo\n b) Circulo")
opcion = input("¿Que figura quiere calcular (Escriba T o C)? ")
area = 0
pi = 3.141592

if (opcion.lower() == "t"):
    base = float(input("Base: "))
    altura = float(input("Altura: "))
    area = (base * altura) / 2
    print("El triangulo de base",base,"y altura",altura,"tiene un area de:",area)

elif (opcion.lower() == "c"):
    radio = float(input("Radio: "))
    area = (pi * radio**2)
    print("El triangulo de radio", radio, "tiene un area de:", area)

else:
    print("Opcion invalida")