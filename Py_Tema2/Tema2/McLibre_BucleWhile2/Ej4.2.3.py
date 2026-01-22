num1 = int(input("Ingresa un numero: "))
num2 = int(input(f"Ingresa un numero mayor que {num1}: "))

if (num2 > num1):
    num1 = num2-1

while (num2 > num1):
    num2 = int(input(f"Ingresa un numero mayor que {num2}: "))
    if (num1+1 >= num2):
        break
    else:
        num1 = num2-1
print(num2,"no es mayor que",num1+1)