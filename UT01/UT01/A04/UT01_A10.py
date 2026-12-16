"""Evaluación de expresiones y año bisiesto"""
#a) 5 + 3 * 2 ** 2         = 17
#b) (5 + 3) * 2 ** 2       = 32
#c) 17 // 5 * 5 + 17 % 5   = 17
#d) -9 // 4 y -9 % 4       = -3 y -1
#e) not 3 > 2 or 1 == 1.0  = true
#f) 4 > 2 > 1              = true
#g) "casa" < "Casa"        = false
#h) 3 > 2 and "a" in "hola" or 1 / 0 > 0   = true
#i) 2 ** -1                = -2



#Parte B. Un año es bisiesto si es divisible entre 4 y no entre 100, salvo que lo sea entre 400.
#Asigna a es_bisiesto la expresión booleana para el año guardado en anio, sin estructuras de
#control.


anio = 2024
#anio = 2000
#anio = 1900
#anio = 2026

es_bisiesto = (anio % 4 == 0 and anio % 100 != 0) or anio % 400 == 0

print(es_bisiesto)

