"""programa que lee tres numeros enteros para ver
cual es el mayor, y tambien ver si es par o impar y/o multiplo de 5"""

#vamos a pedirle al usuario los tres numeros que se necesitan para el programa, estos deben ser enteros
primer_numero = int(input("el primer numero es: "))
segundo_numero = int(input("el segundo numero es: "))
tercer_numero = int(input("el tercer numero es: "))


#hacemos la estructura comparativa qu esel
if primer_numero > segundo_numero and primer_numero > tercer_numero:
    mayor_numero = primer_numero
    print(f"{primer_numero} es mayor que los otros dos numeros")
if  segundo_numero > tercer_numero:
    mayor_numero = segundo_numero
    print(f"{segundo_numero} es mayor que los otros dos numeros")
else:
    mayor_numero = tercer_numero
    print(f"{tercer_numero} es mayor que los otros dos numeros ")


if mayor_numero % 2 == 0:
    print(f"{mayor_numero} es par")
else:
    print(f"{mayor_numero} es impar")

if mayor_numero % 5 == 0:
    print(f"{mayor_numero} es multiplo de 5")
else:
    print(f"{mayor_numero} no es multiplo de 5")

