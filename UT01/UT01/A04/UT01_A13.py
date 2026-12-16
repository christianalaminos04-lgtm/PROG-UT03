"""un programa que te dice cuantos años cumples el año que viene y te da la media de tus notas"""

#pedimos al usuario todos los datos requeridos para el programa
nombre = input("introduce tu nombre: " )
edad = input("introduce tu edad: " )
nota1 = input("introduce tu primer nota: " )
nota2 = input("introduce tu segunda nota: " )
nota3 = input("introduce tu ultima nota: " )

# cambiamos tipos de las variables para poder usarlos correctamente
edad = int(edad)
nota1 = float(nota1.replace(",", "."))
nota2 = float(nota2.replace(",", "."))
nota3 = float(nota3.replace(",", "."))

print("hola " + nombre + "." + " el año que viene tendras", (edad + 1),
    "años.", "\n tu nota media es ", (nota1 + nota2 + nota3) / 3)

