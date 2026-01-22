num1 = int(input("Ingresa un numero mayor que 1 "))
primo = True
if (num1 < 1):
    print("Imposible")
else:
    for i in range(2,num1-1):
        if (num1 % i == 0):
            primo = False

if (primo):
    print(num1,"es primo")
else:
    print(num1,"no es primo")