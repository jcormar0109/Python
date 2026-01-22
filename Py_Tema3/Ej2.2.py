def printFirstHalf(anchura, times):
    width = anchura-times
    for i in range(1, width + 1):
        for j in range(i):
            print("* ", end="")
        print()
    printSecondHalf(anchura-times)


def printSecondHalf(anchura):
    for i in range(1, anchura):
        for j in range(anchura - i):
            print("* ", end="")
        print()

anchura = int(input("Anchura del triángulo: "))
for i in range(0, anchura):
    printFirstHalf(anchura, i)
