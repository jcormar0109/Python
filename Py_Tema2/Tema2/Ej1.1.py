nota = int(input("Escribe tu nota (0-10): "))

if nota > 10 or nota < 0:
    print("Nota no valida")

if nota >= 0 and nota < 5:
    print("Estas suspenso")

if nota >= 5 and nota < 7:
        print("Tienes un aprobado")

if nota >= 7 and nota < 9:
        print("Tienes un notable")

if nota > 8 and nota < 11:
    print("Tienes un sobresaliente")