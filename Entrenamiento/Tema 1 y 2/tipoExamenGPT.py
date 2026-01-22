balance = 1000

while (True):
    print("\n1. Consultar saldo\n2. Depositar dinero\n3.Retirar dinero\n4.Salir")
    choice = int(input("Eliga una opcion: "))
    
    if (choice == 1): 
        print("Saldo actual:",balance,"€")
    
    elif (choice == 2):
        money = int(input("Introduce cuanto quieres añadir: "))
        if (money < 0):
            print("Error, la cantidad no puede ser un valor negativo")
        else:
            balance += money
            print("Has añadido",money,"€ al saldo actual")
    
    elif (choice == 3):
        money = int(input("Introduce cuanto quieres sacar: "))
        if (money <= balance):
            balance -= money
            print("Has sacado",money,"€")
        elif(money > balance):
            print("ERROR, el dinero no puede ser superior al saldo actual")
        elif (money < 0):
            print("ERROR, la cantidad no puede ser un valor negativo")
    elif (choice == 4):
        break
    
    else:
        print("ERROR, opcion no valida")