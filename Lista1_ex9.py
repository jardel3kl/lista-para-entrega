# 9. Faça um algoritmo que leia 3 números e imprima a média deles.

media = 0
for i in range(3):
    valor = int(input("Escreva o valor: "))
    media = media + valor

media = media / 3
print ("Essa é a média dos valores",media)