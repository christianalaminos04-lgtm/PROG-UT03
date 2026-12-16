"""Presupuesto de vallado y césped de una parcela."""

largo = 32.5
ancho = 18
cesped = 4.25
valla = 12.75

perimetro = (largo + ancho) * 2
area = largo * ancho

coste_valla = perimetro * valla
coste_Cesped = area * cesped

print("Parcela de", largo, "metros de largo y", ancho, "metros de largo")
print("el Vallado cuesta:", (largo * 2 + ancho * 2) * valla, "euros")
print("y el Césped costará:", largo * ancho * cesped, "euros")
print("esto costará en su totalidad:", coste_valla + coste_Cesped )

#largo = 32.5 ancho = 18 cesped = 4.25 valla = 12.75 area = largo * ancho
#perimetro = (largo + ancho) * 2
#coste_valla = perimetro * precio_valla
#coste_cesped = parcela_area * precio_cesped
#precio_total = coste_valla + coste cesped


