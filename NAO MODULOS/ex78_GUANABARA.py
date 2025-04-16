'''
lista = []
for num in range (0,5):
    numero = int(input("Digite um numero: "))
    lista.append(numero)
    if num == 0:
        maior = numero
        menor = numero
    else:
        if numero > maior:
            maior = numero
        elif numero < menor:
            menor = numero
print(f"O maior numero da lista foi {maior}, e esta na posicao {lista.index(maior)}")
print(f"O menor numero da lista foi {menor}, e esta na posicao {lista.index(menor)}")
'''
lista = []
for n in range(0,5):
    lista.append(int(input("Digite um numero: ")))
    if n == 0:
        maior = lista[n]
        menor = lista[n]
    else:
        if lista[n] > maior:
            maior = lista[n]
        elif lista[n] < menor:
            menor = lista[n]
print(f"O maior numero da lista foi {maior}, e apareceu na(s) posicoes: ", end= "")
for pos, num in enumerate(lista):
    if num == maior:
        print(f"{pos} ", end= "")
print("")

print(f"O menor numero da lista foi {menor}, e apareceu na(s) posicoes: ", end= "")
for pos, num in enumerate(lista):
    if num == menor:
        print(f"{pos} ", end= "")

