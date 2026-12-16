""" Adivina el numero """

# importamos la funcion random que genera RNG con comandos propios
import random

#establecemos un numero maximo de intentos permitidos
MAX_INTENTOS = 7

#hacemos el rango minimo y maximo del numero aleatorio y establecemos variables para el codigo posterior
numero_secreto = random.randint(1, 100)
has_acertado = False
intentos = 0

# creamos el bucle en el que si no cumples ambas condiciones fallas a los 7 intentos y establecemos
# las 2 opciones de que el numero sea mayor o menor como pista para el usuario
while has_acertado == False and intentos < MAX_INTENTOS:
    respuesta = int(input("Escribe un numero entre 1 y 100: "))
    print("Intento", intentos + 1, ": ")
    if respuesta < numero_secreto:
        intentos += 1
        print("Es mayor")
    else:
        if respuesta > numero_secreto:
            intentos += 1
            print("Es menor")
        else:
            has_acertado = True
            print("Acertado en ", intentos + 1, " intentos!")





