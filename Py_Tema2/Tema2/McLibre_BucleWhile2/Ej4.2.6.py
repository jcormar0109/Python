limite = float(input(f"Escriba el valor limite: "))
sum = 0;

while (limite <= 0):
    limite = float(input("EL limite tiene que ser mayor que cero, Intentalo de nuevo: "))

sum = num1 = float(input(f"Escriba un numero: "))

while (sum < limite):
    num1 = float(input(f"Escriba otro numero: "))
    sum += num1

print("Has superado el limite, la suma de los numeros es",sum)
