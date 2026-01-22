def printFirstHalf(anchura):
    for i in range(1, anchura + 1):
        for j in range(i):
            print("* ", end="")
        print()
    printSecondHalf(anchura)


def printSecondHalf(anchura):
    for i in range(1, anchura):
        for j in range(anchura - i):
            print("* ", end="")
        print()

anchura = int(input("Anchura del triángulo: "))
printFirstHalf(anchura)
