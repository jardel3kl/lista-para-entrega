produtos = []

while True:

    preco = float(input("Digite o preco: "))

    if preco < 0:
        break

    produtos.append(preco)

total = 0

for preco in produtos:
    total = total + preco

desconto = 0

if len(produtos) > 10:
    desconto = total * 0.05

final = total - desconto

print("Quantidade:", len(produtos))
print("Valor bruto:", total)
print("Desconto:", desconto)
print("Valor final:", final)