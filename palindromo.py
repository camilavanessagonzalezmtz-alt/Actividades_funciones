# Palíndromo

texto = input("Ingresa una palabra: ")

texto = texto.lower()

if texto == texto[::-1]:
    print("Es un palíndromo")
else:
    print("No es un palíndromo")