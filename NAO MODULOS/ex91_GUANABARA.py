#TENTATIVA FALHA
'''
from time import sleep
from random import randint
djogadas = {}
djogadas["jogador1"] = randint(1, 6) #3
djogadas["jogador2"] = randint(1, 6) #4
djogadas["jogador3"] = randint(1, 6) #2
djogadas["jogador4"] = randint(1, 6) #6
for k, v in djogadas.items():
    print(f"O {k} tirou {v}")
    sleep(0.5)
print()
print("-=" * 15)
print("RANKING dos jogadores:\n")
cont = 0
colocacao = {"primeiro": 0, "segundo": 0, "terceiro": 0, "quarto": 0}
for k, v in djogadas.items():
    if cont == 0:
        colocacao["primeiro"] = v
        cont += 1
    else:
        for ke, va in colocacao.items(): 
            if v > colocacao[va]:
                colocacao[ke] = v
                cont += 1
                break
'''
from time import sleep
from random import randint
import operator
djogadas = {}
qnt = int(input("Quantos jogadores vao jogar? "))
for n in range(1, qnt +1): 
    djogadas[f"jogador{n}"] = randint(1, 6) 
for k, v in djogadas.items():
    print(f"O {k} tirou {v}")
    sleep(0.5)
print()
print("-=" * 15)
print("RANKING dos jogadores:\n")
ranking = {}
ranking = sorted(djogadas.items(), key=operator.itemgetter(1), reverse=True)
for i, v in enumerate(ranking):
    print(f"{i + 1}º lugar: {v[0]} com {v[1]}")
    sleep(0.5)

