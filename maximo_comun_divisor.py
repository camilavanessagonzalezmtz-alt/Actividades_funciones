# Máximo común divisor (MCD)

a = int(input("Ingresa el primer número: "))
b = int(input("Ingresa el segundo número: "))

while b != 0:
    a, b = b, a % b

print("El MCD es:", a)