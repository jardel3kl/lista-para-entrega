def ordenar(a, b, c):

    if a > b:
        a, b = b, a

    if a > c:
        a, c = c, a

    if b > c:
        b, c = c, b

    print(a)
    print(b)
    print(c)

x = int(input("Digite o primeiro: "))
y = int(input("Digite o segundo: "))
z = int(input("Digite o terceiro: "))

ordenar(x, y, z)