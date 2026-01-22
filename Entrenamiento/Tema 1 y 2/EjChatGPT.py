def checkNumbers():
    global cero,positives,negatives
    for i in range (len(numbers)):
        if (numbers[i] == 0): cero += 1
        elif (numbers[i] < 0): negatives += 1
        elif (numbers[i] > 0): positives += 1

numbers = []
positives = 0
negatives = 0
cero = 0

for i in range (10):
    num = int(input("Introduce un numero: "))
    numbers.append(num)

checkNumbers()

print("Cantidad de numeros postivos:",positives,
      "\nCantidad de numeros negativos:",negatives,
      "\nCantidad de ceros:",cero)
