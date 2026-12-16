"""calculador de precio de una entrada de cine"""

PRECIO_GENERAL = 9
PRECIO_REDUCIDO = 6
DESCUENTO = 0.25
SUPLEMENTO = 1

edad = int(input("Ingrese la edad: "))
dia = int(input("Ingrese el dia: "))

if edad < 0 or (dia < 1 or dia > 7):
    print(f" los datos ingresados son invalidos ")
    exit()

if edad < 12 or edad > 64:
    precio = PRECIO_REDUCIDO
else:
    precio = PRECIO_GENERAL


if dia == 6 or dia == 7:
    precio = precio + SUPLEMENTO


if dia == 3:
    descontado = precio * DESCUENTO
    precio = precio - descontado


print(f"Edad: {edad}")
print(f"Dia de la semana: {dia}")
print(f"Precio de la entrada: {precio:.2f} €")
