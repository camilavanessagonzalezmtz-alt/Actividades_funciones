# Número primo

numero = int(input("Ingresa un número: "))

if numero < 2:
    print("No es un número primo")
else:
    primo = True

    for i in range(2, numero):
        if numero % i == 0:
            primo = False
            break

    if primo:
        print("Es un número primo")
    else:
        print("No es un número primo")