# 5. Faça um algoritmo que leia 5 números e imprima quantos números maiores que
# 100 foram digitados.

i = 0 
valor = 0
acumulador = 0 

while i < 5:
    valor = int(input("Escreva o número: "))
    i += 1

    if valor > 100:
        acumulador += 1
    else:
        ()
print ("Essa é a quantidade de numero maiores que 100: ",acumulador)

