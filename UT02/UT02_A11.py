""" piedra papel o tijera contra un clanker"""

import random

operador = int(input("1. Piedra 2. Papel 3. Tijera: "))
victoria_ORD = 0
victoria_Usu = 0


while operador < 1 or operador > 3:
    print("no ha seleccionado una opcion valida")
    operador = int(input("1. Piedra 2. Papel 3. Tijera: "))

while victoria_ORD < 3 and victoria_Usu < 3:
    ordenador = random.randint(1, 3)

    match ordenador:
        case 1:
            print("el ordenador ha sacado piedra.")
            if operador == 3:
                victoria_ORD += 1
                print ("ha ganado el ordenador")
            if operador == 2:
                victoria_Usu += 1
                print ("ha ganado el jugador")
        case 2:
            print("el ordenador ha sacado papel.")
            if operador == 1:
                victoria_ORD += 1
                print("ha ganado el ordenador")
            if operador == 3:
                victoria_Usu += 1
                print("ha ganado el jugador")
        case 3:
            print("el ordenador ha sacado tijera.")
            if operador == 2:
                victoria_ORD += 1
                print("ha ganado el ordenador")
            if operador == 1:
                victoria_Usu += 1
                print("ha ganado el jugador")

    operador = int(input("1. Piedra 2. Papel 3. Tijera: "))
    while operador < 1 or operador > 3:
        print("no ha seleccionado una opcion valida")
        operador = int(input("1. Piedra 2. Papel 3. Tijera: "))

    print("marcador (tu - ordenador) = ", victoria_Usu, "-", victoria_ORD)

if victoria_Usu == 3:
    print("has ganado!")
else:
    print("ha ganado el ordenador")
