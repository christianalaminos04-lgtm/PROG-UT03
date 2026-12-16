"""Suma de números hasta un 0"""

#declaramos las variables que serán usadas, y pedimos al usuario el primer numero que iniciara el bucle0
cantidad_leida = 0
suma_total = 0
cantidad_positiva = 0
numero = int(input("introduzca numeros enteros para sumarlos (pulse el 0 para terminar la suma):"))

#comenzamos bucles los cuales registran diferentes datos de los calculos en las variables establecidas
while numero != 0:
    cantidad_leida += 1
    suma_total = suma_total + numero
    if numero > 0:
        cantidad_positiva += 1
    numero = int(input("Número (0 para terminar): "))

#aqui damos los resultados finales y hacemos un print final del bucle para enseñar el uso del 0 en el
#bucle
print("Número (0 para terminar): ", numero)
print("Números leídos: ", cantidad_leida)
print("Suma: ", suma_total)
print("Positivos: ", cantidad_positiva)

