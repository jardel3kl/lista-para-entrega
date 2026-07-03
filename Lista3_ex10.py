numero = 2

while numero <= 20000:
    divisor = 2
    primo = True

    while divisor < numero:
        if numero % divisor == 0:
            primo = False
        divisor += 1

    if primo:
        print(numero)

    numero += 1