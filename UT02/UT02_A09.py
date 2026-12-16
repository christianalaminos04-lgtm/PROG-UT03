""" Menú de conversión de unidades """

KILOMETROS_A_MILLAS = 0.621371

salida = False

while salida == False:
    print("1. Kilómetros a millas")
    print("2. Millas a kilómetros")
    print("3. Grados Celsius a Fahrenheit")
    print("4. Grados Fahrenheit a Celsius")
    print("0. Salir")

    operador = input()
    print("Opción: ", operador)

    match operador:
        case "1":
            kilometros = float(input("kilometros: "))
            resultado = kilometros * KILOMETROS_A_MILLAS
            resultado = round(resultado,2)
            print(f"{kilometros}{"km = "}{resultado}{" millas"}")
        case "2":
            millas = float(input("millas: "))
            resultado = millas / KILOMETROS_A_MILLAS
            resultado = round(resultado, 2)
            print(millas, "millas = ", resultado, "kilometros")
        case "3":
            celsius = float(input("celsius: "))
            farenheit_formula = celsius * 9 / 5 + 32
            farenheit_formula = round(farenheit_formula, 2)
            print(celsius, "celsius = ", farenheit_formula, "farenheit" )
        case "4":
            farenheit = float(input("farenheit: "))
            celsius_formula = (farenheit - 32) * 5 / 9
            celsius_formula = round(celsius_formula, 2)
            print(farenheit, "farenheit = ", celsius_formula, "celsius")
        case "0":
            salida = True
        case _:
            print("Opción no valida")

print("Programa finalizado")
