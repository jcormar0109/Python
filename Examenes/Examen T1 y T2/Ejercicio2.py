num1 = 1
cont = 0
sum = 0
while (num1 > 0):
    num1 = int(input("Introduce un número: "))
    if (num1>0):
        cont += 1
        sum += num1
    
print("Has introducido",cont,"números.\nSuma total:",sum,"\nMedia:",format(sum/cont,"0.2f"))
    