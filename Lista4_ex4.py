def baskara(a, b, c):
    delta = b * b - 4 * a * c

    if delta >= 0:
        x1 = (-b + delta ** 0.5) / (2 * a)
        x2 = (-b - delta ** 0.5) / (2 * a)

        print(x1)
        print(x2)
    else:
        print("Nao existe raiz.")

a = float(input("Digite a: "))
b = float(input("Digite b: "))
c = float(input("Digite c: "))

baskara(a, b, c)