#HECHO POR JAVIER CORDERO MARTIN

frutas = {
    "manzana": 2.5,
    "pera": 2.0,
    "naranja": 1.8,
    "plátano": 2.2
}

def existe(fruta):
    return fruta in frutas

def precioTotal(fruta, cantidad):
    return round(frutas[fruta] * cantidad,2)


seguir = True

while seguir:
    try:
        eleccion = input("¿Quieres ver las frutas que hay? (s/n): ").lower()

        if eleccion == "s".lower() or eleccion == "si".lower():

            for fruta in frutas.keys():
                print(fruta)

        elif eleccion != "n".lower() and eleccion != "no".lower():
            raise ValueError

        try:
            fruta = input("Introduce el nombre de la fruta: ")

            if existe(fruta) != True:
                raise ValueError

            try:
                cantidad = int(input("Introduce la cantidad vendida (en kilos): "))

                if cantidad > 0:
                    total = precioTotal(fruta, cantidad)
                    print(f"El precio total de la venta es: {total}€")
                else:
                    raise ValueError

            except ValueError:
                print("ERROR, la cantidad tiene que ser un numero superior a 0")



        except ValueError:
            print("ERROR, la fruta no existe en la fruteria.")

        seguir2 = True
        while seguir2:
            try:
                eleccion = input("¿Quieres hacer otra consulta? (s/n): ")

                if eleccion == "n".lower() or eleccion == "no".lower():
                    seguir = False
                    seguir2 = False
                elif eleccion == "s".lower() or eleccion == "si".lower():
                    seguir2 = False
                else:
                    raise ValueError


            except ValueError:
                print("ERROR, la eleccion no puede ser diferente de s o n")


    except ValueError:
        print("ERROR, la eleccion no puede ser diferente de s o n")

print("Gracias por confiar en nosotros, hasta la próxima")