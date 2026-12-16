"""calculadora simple de cuatro operaciones"""

#establecemos las variables bases mediante pedirselas al usuario

numero_1 = (input("Ingrese un numero: "))
operador = (input("Ingrese operador: "))
numero_2 = (input("Ingrese el segundo numero: "))

#aqui reemplazamos la coma gramatical por el punto matematico y añado por si acaso
#un reemplazo de la x ya que se usa mucho a nivel bajo como simbolo de multiplicacion

numero_1 = float(numero_1.replace(",", "."))
numero_2 = float(numero_2.replace(",", "."))
operador = str(operador.replace("x", "*"))


#comenzamos los prints

print("primer numero: ", numero_1)

#metemos la variabiliad de respuestas para el operador con un match, el cual admite solo
#las 4 operaciones ya decididas, en caso contrario comentara que el valor es incorrecto

match operador:
    case "+":
        print("Operación (+ - * /): +")
        resultado = numero_1 + numero_2
    case "-":
        print("Operación (+ - * /): -")
        resultado = numero_1 - numero_2
    case "*":
        print("Operación (+ - * /): x")
        resultado = numero_1 * numero_2
    case "/":
        print("Operación(+ - * /): /")
        resultado = numero_1 / numero_2
    case "_":
        print("Operación no válida:", operador)

print("segundo numero: ", numero_2)

#por ultimo cambiamos resultado para que pueda ser representado gramaticalmente con solo 2
#decimales como se nos pidio

resultado = round(resultado,2)
resultado = str(resultado)
resultado = resultado.replace(".", ",")

print(f"{"resultado: "} {resultado}")
