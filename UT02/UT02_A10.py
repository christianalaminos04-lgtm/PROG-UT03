""" Números primos y suma de dígitos """

#establecemos las variables necesarias para las proximas operaciones y pedimos al usuario el numero
#con el que trabajaremos para los primos

numero = int(input("Número: "))
cifras_totales = 0
suma_total = 0

#hacemos un bucle doble, uno para comprobar si es primo y el otro para ir recorriendo las cifras
#necesarias

for n in range(2, numero):
    es_primo = n > 1
    divisor = 2
    while divisor * divisor <= n and es_primo:
        if n % divisor == 0:
            es_primo = False
        else:
            divisor += 1

    if es_primo:
        print(n, end=" ")


#segunda parte, aqui pedimos un numero que pondremos en string para poder ver cada cifra singular
#y luego los procesamos como interger para poder sumarlos todos

numero_entero_positivo = str(input("Ingrese un numero positivo: "))

for letra in numero_entero_positivo:
    cifras_totales += 1
    suma_total = int(letra) + suma_total
print(numero_entero_positivo, "tiene", cifras_totales, "cifras, que suman", suma_total)


    # Parte A. Lee n y muestra en una línea los primos de 2 a n: un bucle externo recorre los números y, para cada uno,
    #se comprueba si es primo como en E4.3.
    #Parte B. Lee un entero positivo y muestra cuántas cifras tiene y cuánto suman, con % y //.