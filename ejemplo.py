saldo = 100
bucle = False

print("menu")



while bucle == False:
    opcion = input("ingrese una opcion: ")
    match opcion:
        case 1:
            print()
        case 0:
            bucle = True
            print(bucle)
        case _:
            print()