"""factura alineada con el formato europeo"""

#1 """Tabla alineada en columnas."""
#2
#3 print(f"{' Inventario ':=^32}")
#4 print(f"{'Producto':<12}{'Unidades':>10}{'Precio':>10}")
#5 print("-" * 32)
#6 print(f"{'Teclado':<12}{3:>10}{24.5:>10.2f}")
#7 print(f"{'Ratón':<12}{12:>10}{9.95:>10.2f}")
#8 print(f"{'Monitor':<12}{1:>10}{189:>10.2f}")


#Establecemos la unica constante que es el iva
IVA = 0.21


#definimos las variables de cada registro con los valores correctos
concepto1 = "portátil"
cantidad1 = 1
precio1 = 849
importe1 = precio1 * cantidad1

concepto2 = "ratón"
cantidad2 = 2
precio2 = 19.95
importe2 = precio2 * cantidad2

concepto3 = "Monitor"
cantidad3 = 2
precio3 = 189.9
importe3 = precio3 * cantidad3


#hacemos los calculos necesarios sobre los datos establecidos
base_imponible = importe1 + importe2 + importe3
iva_total = base_imponible * IVA
iva_total_redondeado = round(iva_total, 2)
total = (base_imponible + iva_total_redondeado)


#aqui imprimimos de manera visual las variables y las organizamos de la manera requerida
print(f"{'Producto':<12}{'Unidades':>10}{'Precio':>10}{'total':>10}")
print("-" * 42)
print(f"{concepto1:<12}{cantidad1:>10}{precio1:>8.2f}{" €"} {importe1:>8.2f}", "€")
print(f"{concepto2:<12}{cantidad2:>10}{precio2:>8.2f}{" €"} {importe2:>8.2f}", "€")
print(f"{concepto3:<12}{cantidad3:>10}{precio3:>8.2f}{" €"} {importe3:>8.2f}", "€")
print("-" * 42)
print(f"{"Base imponible":<30} {base_imponible:>10.2f}", "€")
print(f"{"IVA (21%)":<30} {iva_total_redondeado:>10.2f}", "€")
print(f"{"Total":<30} {total:>10.2f}", "€")


