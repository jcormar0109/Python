try:
    colores = { 'rojo':'red', 'verde':'green', 'negro':'black' }
    colores['blanco']
except IndexError:
    print("No existe un elemento con el indice indicado")
