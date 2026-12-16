"""prediccion de unos programas de python"""

#"""Predice el orden de los mensajes (1)."""

#for divisor in range(2, -1, -1):
#    try:
#        print("Dividiendo entre", divisor)
#        resultado = 10 // divisor
#    except ZeroDivisionError:
#        print("No se puede dividir entre 0")
#    else:
#        print("Resultado:", resultado)
#    finally:
#        print("Fin del intento")

# ya que comienza en 2 y va restando 1 cada vez, este programa hara el bucle correctamente 2
# veces, con valores de 5 y 10, despues de esto dara error y esto causara que se haga print
# del texto de la excepccion

# el resultado despues de la excepccion resulto ser el mismo

#"""Predice el orden de los mensajes (2)."""

#for caracter in "4x0":
#    try:
#        numero = int(caracter)
#        print("Inverso de", numero, "=", 1 / numero)
#    except ValueError:
#        print(caracter, "no es una cifra")
#    except ZeroDivisionError:
#        print("El 0 no tiene inverso")
#        print("Fin")

# en la primera vuelta del bucle esta funcionara correctamente, pero luego en el x hara el
# error de valores y por ultimo sera el error de cero division que terminara el programa

# el programa actuo de la manera que pense que lo haria y printeo correctamente los mensajes

#"""Predice el orden de los mensajes (3)."""
#
#texto = "12"
#try:
#   print("Inicio")
#   total = texto + 5
#   print("Total:", total)
#except ValueError:
#       print("Valor no válido")
#finally:
#       print("Bloque finally")
#print("Fin del programa")

# printeara correctamente el codigo ya que el valor string que hay se puede convertir en int
# sin problemas

# pues resulta que no, que el tipado es fuerte.