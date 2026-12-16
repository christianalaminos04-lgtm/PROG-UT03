""" Triángulo de asteriscos y tablas de multiplicar """

#establecemos las variables de la piramide y le pedimos al usuario el alto de la misma
tamaño = 0
ancho = 0

altura = int(input("indique la altura de su piramide de asteriscos: "))

#establecemos las variables que necesitaremos para poner todas las tablas del 1 al 10
tabla = 0
registro = 0

# establecemos al usuario la altura de la piramide la cual posteriormente ponemos un
# bucle para que lo printee
print ("Altura: ", altura)

while tamaño < altura:
    tamaño += 1
    for ancho in range(0, tamaño):
        ancho += 1
        print("*", end="")
    print()

print()

#damos un poco de espacio y hacemos el bucle doble para poder crear
#de manera automatica y ajustable la cantidad de tablas y registros

for tabla in range(0, 10):
    tabla += 1
    print("tabla del: ", tabla)
    for registro in range(0, 10):
        registro += 1
        print(tabla, " x ", registro, " = ", tabla * registro)
    print()


#Escribe un programa con bucles anidados (ejemplo de ejecución en página siguiente):
#Parte A. Lee la altura y dibuja un triángulo de asteriscos. Cada asterisco se escribe con print("*", end="") en
#el bucle interno, sin multiplicar cadenas.
#Parte B. Muestra las tablas de multiplicar del 1 al 10, una detrás de otra, cada una con su título y separada por
#una línea en blanco, con los números alineados.