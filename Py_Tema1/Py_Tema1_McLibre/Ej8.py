num = int(input("Ingresa una cantidad (entera): "))
gruesas = num//144
num2 = num%144
docena = num2//12
unidad = num2%12
print(num,"unidades son",gruesas,"gruesas,",docena,"docenas y ",unidad,"unidades")