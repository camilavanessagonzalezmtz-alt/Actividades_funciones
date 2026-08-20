# Raíz cuadrada

import math

numero = float(input("Ingresa un número: "))

if numero >= 0:
    resultado = math.sqrt(numero)
    print("La raíz cuadrada es:", resultado)
else:
    print("No se puede calcular la raíz cuadrada de un número negativo")