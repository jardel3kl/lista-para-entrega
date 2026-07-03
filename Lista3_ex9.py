n = int(input("Digite um numero: "))

fatorial = 1

while n > 0:
    fatorial = fatorial * n
    n -= 1

print("Fatorial:", fatorial)