def printRectangle(width, height,char):
    for i in range(height):
        for j in range(width):
            print(f"{char} ", end="")
        print()

anchura = int(input("Anchura del rectángulo: "))
altura = int(input("Altura del rectángulo: "))
char = input("Caracter a utilizar: ")

printRectangle(anchura, altura,char)


