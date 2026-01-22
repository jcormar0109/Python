num1 = int(input("Ingresa un numero positivo "))
sum = 0
nums = []
salida = "";
if (num1 < 0):
    print("Imposible")
else:
    num2 = int(input(f"Ingresa un numero mayor que {num1} " ))

    if (num2 <= num1):
        print("Imposible")
    else:
        for i in range(num1,num2+1):
            nums.append(i)
            sum += i
            if (i < num2):
                salida += f"{str(i)} + "
            else:
                salida += f"{str(i)} = {str(sum)}"
        print("La suma desde", num1, "hasta", num2, "es", sum)
        print(salida)