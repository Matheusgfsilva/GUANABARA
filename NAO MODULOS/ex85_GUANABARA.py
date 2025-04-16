#FORMA ERRADA(MAIS DE UMA LISTA)
'''
lnum = []
lpar = []
limp = []
for i in range(0, 7):
    num = int(input("Digite um numero: "))
    lnum.append(num)
    lnum.sort
for pos, p in enumerate(lnum):
    if p % 2 == 0:
        lpar.append(lnum[pos])
for pos, i in enumerate(lnum):
    if i % 2 == 1:
        limp.append(lnum[pos]) 
print(f"Os numeros pares digitados foram: {lpar}")
print(f"Os numeros impares digitados foram: {limp}")
'''
lnum = [[], []]
for i in range(0, 7):
    num = int(input("Digite um numero: "))
    if num % 2 == 0:
        lnum[0].append(num)
    elif num % 2 == 1:
        lnum[1].append(num) 
print(f"Os numeros pares digitados foram: {lnum[0]}")
print(f"Os numeros impares digitados foram: {lnum[1]}")