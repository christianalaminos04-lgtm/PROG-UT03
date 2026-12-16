"""UT02_A13. Lectura validada de notas entre 0 y 10."""


def leer_nota():
    """Pide una nota hasta que es válida y la devuelve."""
    # Escribe aquí la lectura validada, como en E5.5
    valido = False
    while not valido:
        numero_notas = input("Nota: ").replace(",",".")
        try:
            nota = float(numero_notas)
            if nota > 0 and nota <= 10:
                valido = True
            else:
                print("Debe ser mayor que 0 o inferior a 10.")
        except ValueError:
            print(numero_notas, "no es un número.")
    print("Nota (0-10): ", numero_notas)

    return nota


#Programa principal: lee las tres notas y muestra la media
nota1 = leer_nota()
nota2 = leer_nota()
nota3 = leer_nota()
print(f"{"nota media: "}{(nota1 + nota2 + nota3) / 3:.2f}")