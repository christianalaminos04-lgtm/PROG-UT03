"""Suma de los pares y vocales de un texto"""

#establecemos todas las vocales permitidas en el programa para futuro uso
VOCALES = "aeiouáéíóúüAEIOUÁÉÍÓÚÜ"

#establecemos variables y pedimos los datos requeridos al ususario, he separado el input de texto ya
#que corresponde a otro apartado del codigo
n = int(input("Ingrese un numero entero: "))
contador = 0
suma_while = 0
suma_for = 0


texto = input("Ingrese un texto para ver cuantas vocales tiene: ")
vocales = 0

#establecemos los bucles while y for con sus diferentes caracteristicas para la lectura
#de caracteres pares en el numero introduccido

while contador < n:
    contador += 2
    suma_while += 1

print("Suma de los pares (while): ",suma_while)

for n in range(0, n, 2):
    suma_for += 1

print("Suma de los pares (for): ",suma_for)

#aqui hacemos el bucle que lee cada letra de la frase para encontrar las vocales y posteriormente
#printamos por pantalla la informacion recaudada de esta operacion
for letra in texto:
    if letra in VOCALES:
        vocales += 1

print("Texto: ", texto)
print("Vocales: ",vocales)




