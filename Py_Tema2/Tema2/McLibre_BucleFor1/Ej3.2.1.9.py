num1 = int(input("Ingresa un numero positivo "))
sum = 0
if (num1 < 0):
    print("Imposible")
else:
    num2 = int(input(f"Ingresa un numero mayor que {num1} " ))

    if (num2 <= num1):
        print("Imposible")
    else:
        for i in range(num1,num2+1):
            sum += i
        print("La suma desde", num1, "hasta", num2, "es", sum)

