"""Bucles sin sentencias de salto"""


#BUCLE 1. PY
#"""Pide la contraseña hasta que se escribe la correcta."""

#CLAVE = "python26"

#intentos = 0
#texto = ""

#while texto != CLAVE:
#    texto = input("Contraseña: ")
#    intentos += 1
#    print("Contraseña incorrecta")
#print("Acceso concedido en el intento", intentos)

#BUCLE 2. PY
#"""Muestra el menor divisor mayor que 1 de un número."""

#numero = int(input("Número (mayor que 1): "))
#divisor = 2

#while divisor <= numero and numero % divisor != 0:
#    divisor += 1

#print("menor divisor: ", divisor)

"""Bucles con continue: predice la salida."""

# Bucle 1
for n in range(1, 8):
    if n % 2 == 0:
        continue
    print(n, end=" ")
print()

# Bucle 2
total = 0
for n in range(1, 6):
    if n == 3:
        continue
    total += n
print("Total:", total)
# Bucle 3

consonantes = 0

for letra in "programa":
    if letra in "aeiou":
        continue
    consonantes += 1
print("Consonantes:", consonantes)

#bucle 1, creo que va a printear 4 "n" espaciadas

#bucle 2, creo que va a printear 18 ya que el continue quita la suma de n a total en el paso 3

#bucle 3, creo que va a contar todas las consonantes y esto resultara en printear consonantes: 5

#bucle 1, no lo lei bien, printeo los impares como el numero, n no era string era variable

# bucle 2, sume mal los numeros, salio 12

# bucle 3, si, salio de manera correcta lo que esperaba, tengo que mejorar mi compresion lectora en los
# otros dos...