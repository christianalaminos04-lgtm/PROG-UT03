"""Muestra el intérprete y si es un entorno virtual."""

import sys

print("Intérprete:", sys.executable)
print("¿Entorno virtual?", sys.prefix != sys.base_prefix)



#Intérprete: C:\Users\Daniel\PycharmProjects\WelcomeScreen\.venv\Scripts\python.exe
#¿Entorno virtual? True


#C:\>mkdir DAW
#C:\>cd DAW
#C:\DAW>mkdir UT01_A04prueba
#C:\DAW>cd UT01_A04prueba
#C:\DAW\UT01_A04prueba>python -m venv .venv
#C:\DAW\UT01_A04prueba>.venv\Scripts\activate
#(.venv) C:\DAW\UT01_A04prueba> python C:\Users\Daniel\PycharmProjects\WelcomeScreen\programacion\UT01\UT01\A04\UT01_A04.py
#resultados
#Intérprete: C:\DAW\UT01_A04prueba\.venv\Scripts\python.exe
#¿Entorno virtual? True


#como se puede ver el interprete ha cambiado