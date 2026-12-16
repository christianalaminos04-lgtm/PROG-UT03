"""calculadora real de cuatro operaciones"""

for fila in range(1, 6):
    for columna in range(1, 6):
        print(f"{fila * columna:4}", end="")
    print()