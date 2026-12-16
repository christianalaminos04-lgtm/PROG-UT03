"""Calculadora de la cuota mensual de un préstamo con el sistema de amortización francés, el habitual en las hipotecas, y los
intereses totales"""


# el capital hace referente a la cantidad total del prestamo, interes_anual depende del interes del contrato
#y anios declara la cantidad de años que durará el contrato
capital = 12000
interes_anual = 4.5
anios = 5


#aqui se declara n como el numero de meses totales de los intereses
#i es igual al porcentaje de intereses en un año
i = interes_anual / 100 / 12
n = anios * 12
cuota = capital * i / (1 - (1 + i) ** -n)
total = cuota * n
print(cuota)
print(total - capital)

#PARTE B

# Programa
"""programa que calcula el area de una zona"""

#establecemos los parametros basicos de el area que intentamos calcular
base = 7
altura = 4

#este calculo nos proporcionara el area total
area = base * altura / 2

print(area)
