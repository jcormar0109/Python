def agregar_una_vez (lista, el):
    if el in lista:
        raise ValueError
    else:
        lista.append(el)
try :
    elementos = [1, 5, -2]
    agregar_una_vez(elementos,10);
    agregar_una_vez(elementos,-2);
    agregar_una_vez(elementos,"Hola");
except ValueError:
    print("No se pueden repetir valores")

print(elementos)

