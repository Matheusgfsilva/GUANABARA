from random import randint
from time import sleep
def sorteia(nms):
    print("Sorteando os 5 valores da lista: ", end="")
    for n in range(0, 5):
        aleatorio = randint(0,10)
        print(f"{aleatorio} ", end="", flush=True)
        sleep(0.3)
        numeros.append(aleatorio)
def somaPar():
    soma = 0
    for n in numeros:
        if n % 2 == 0:
            soma += n 
    print(f"\nSomando os valores pares de {numeros}, temos {soma}")

numeros = []
sorteia(numeros)
somaPar()