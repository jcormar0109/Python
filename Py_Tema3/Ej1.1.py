def printRectangle(width, height):
    for i in range(height):
        for j in range(width):
            print("* ", end="")
        print()

anchura = int(input("Anchura del rectángulo: "))
altura = int(input("Altura del rectángulo: "))

printRectangle(anchura, altura)


