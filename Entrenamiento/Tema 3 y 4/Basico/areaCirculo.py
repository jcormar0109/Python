import math


def getArea(r):
    return round(math.pi * (r**2),2)

r = int(input("Introduce el radio: "))

print(getArea(r))
