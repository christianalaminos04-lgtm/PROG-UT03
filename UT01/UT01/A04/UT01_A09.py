"""desglosar los valores referentes de horas segundos y minutos"""

SEGUNDOS_EN_DIA = 86400
SEGUNDOS_EN_HORA = 3600
SEGUNDOS_EN_MINUTO = 60

segundos_totales = 200000

dias = segundos_totales // SEGUNDOS_EN_DIA
resto = segundos_totales % SEGUNDOS_EN_DIA
horas = resto // SEGUNDOS_EN_HORA
resto_horas = resto % SEGUNDOS_EN_HORA
minutos = resto_horas // SEGUNDOS_EN_MINUTO
resto_minutos = resto % SEGUNDOS_EN_MINUTO

print(segundos_totales, "los segundos totales son", dias, "dias", horas, "horas", minutos, "minutos")


# 59 = 0d,0h,0min 3600 = 0d,1,0h 86399min = 0d,23h,59min 200000 = 2d,7h,33min