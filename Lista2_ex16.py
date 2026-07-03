# 16. Fazer um algoritmo para ajudar a bilheteria do metrô. O operador deve informar
# o tipo do bilhete (unitário, duplo ou 10 viagens) e o valor pago pelo passageiro.
# O sistema deve mostrar, então, a quantidade de bilhetes possíveis e o troco que o
# passageiro deve receber.
# Considere a seguinte tabela de preço:
# Bilhete unitário ..................................... 1,30
# Bilhete duplo ........................................ 2,60
# Bilhete de 10 viagens ......................... 12,00

tipo = int(input("Escreva o tipo de bilhete (de 1 a 3): "))
valor = float(input("Escreva o valor: "))

if tipo == 1:
    preco = 1.30
elif tipo == 2:
    preco = 2.60
elif tipo == 3:
    preco = 12.00

quantidade = valor // preco
troco = valor - (quantidade * preco)

print("Essa é a quantidade de bilhetes: ", quantidade)
print("Esse é o troco: ", troco)