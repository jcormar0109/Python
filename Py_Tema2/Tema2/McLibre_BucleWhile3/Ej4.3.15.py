import random
min = int(input("Valor minimo: "))
max = int(input("Valor maximo: "))

while (min > max):
    print("El valor minimo es suprior al maximo, escriba otros valores: ")
    min = int(input("Valor minimo: "))
    max = int(input("Valor maximo: "))

print("Piense un numero entre 0 y 100")
resp = ""
while (resp.lower() != "igual"):
    num1 = random.randint(min, max)
    resp = input(f"¿Es {num1}?: ")
    if (resp.lower() == "mayor"):
        min = num1

    if (resp.lower() == "menor"):
        max = num1
print("Gracias por jugar conmigo")
