""" Cajero automático simplificado """

saldo = 100
final = False

class SaldoInsuficienteError(Exception):
    """ ERROR, EL SALDO ES INSUFICIENTE PARA ESTA OPERACION """
class ImporteNoValidoError(ValueError):
    """ ERROR, EL IMPORTE INGRESADO NO ES UN VALOR VALIDO PARA ESTA OPERACION """



while final == False:
    print("1, ingresar; 2, retirar; 3, consultar; 0, salir:")
    opcion = int(input("Opcion: "))
    match opcion:
        case 1:
            try:
                importe = float(input("Importe: "))
                if importe <= 0:
                    raise ImporteNoValidoError("Importe insuficiente")
                saldo = saldo + importe
            except ImporteNoValidoError as error:
                print(error)
            except ValueError:
                print("el importe no es valido")
        case 2:
            try:
                importe = int(input("Importe: "))
                saldo = saldo - importe
                if saldo <= 0:
                    raise SaldoInsuficienteError("Saldo insuficiente")
            except SaldoInsuficienteError as error:
                print(error)
            except ValueError:
                print("el importe no es valido")
        case 3:
            print(f"Saldo: {saldo:.2f}")
        case 0:
            print("gracias por usar el cajero")
            final = True
        case _:
            print()
            print("hola")

