""" División segura """
try:
    dividendo = float(input("Dividendo: "))
    divisor = float(input("Divisor: "))
    cociente = dividendo / divisor
except ValueError:
    print("«Error: escribe los números con cifras»")
except ZeroDivisionError:
    print("divisor no puede ser 0")
else:
    print(f"{"el cociente es: "}{cociente:.2f}")
finally:
    print(f"programa finalizado")

