"""evaluacion de diferentes valores y los resultados que dan, y un programa que imprime el valor de una
temperatura tanto en celsius como en farenheit"""

#a) int("15") + 5            o crea un valor str "155" o da value error
#b) int(7.8)                 da value error ya que float no puede representarse con int
#c) int(-7.8)                da value error ya que float no puede representarse con int
#d) float("2.50")            da value error ya que es un str y por lo tanto no un valor numerico
#e) str(3) * 3               333
#f) round(4.5)               4
#g) round(5.5)               6
#h) round(3.14159, 3)        4 y 2
#i) True + True + 0.5        "true true 0.5"
#j) bool("0")                True
#k) int("7.0")               value error ya que es un str y por lo tanto no un valor numerico
#l) float("1,5")             da value error tanto por ser str como por tener una coma en vez de un punto

#print(int("15") + 5)
#print(int(7.8))
#print(int(-7.8))
#print(float("2.50"))
#print(str(3) * 3)
#print(round(4.5))
#print(round(5.5))
#print(round(3.14159, 3))
#print(True + True + 0.5)
#print(bool("0"))
#print(int("7.0"))
#print(float("1,5"))

#a) int("15") + 5            pues al final daba 20, supongo que mientras sea un valor numerico si vale
#b) int(7.8)                 lo adapta al 7
#c) int(-7.8)                lo mismo que antes pero negativo
#d) float("2.50")            lo representa correctamente con una decimal menos
#e) str(3) * 3               333
#f) round(4.5)               4
#g) round(5.5)               6
#h) round(3.14159, 3)        pensaba que era valores separados no una aproximacion, esto me pasa por no mirar las notas
#i) True + True + 0.5        aparentemente los true eran 1 y se me olvido
#j) bool("0")                True
#k) int("7.0")               era invalido el literal
#l) float("1,5")             no pudo convertirlo en float por la coma

#Parte B. Lee una temperatura en grados Celsius, que puede tener coma decimal, y muéstrala en
#Fahrenheit (F = C × 9 / 5 + 32). Con 21,5 debe mostrar 70.7.
temperatura = "21,5"
temperatura=(float(temperatura.replace(",", ".")))
print(temperatura)

celsius = temperatura
farenheit = (celsius * 9 / 5 + 32)

print("la temperatura son =", celsius, "en grados celsius")
print("la temperatura son =", farenheit, "en grados farenheit")

#Para leerla:
#texto = input("Temperatura en °C: ")
#que guarda lo escrito como cadena (apartado 10).
