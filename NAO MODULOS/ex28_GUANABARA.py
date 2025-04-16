import random
import time
n = random.randint(1,5)
print("Vou pensar em um numero entre 1 e 5, tente adivinha-lo!\n pensando...")
time.sleep(3)
num = int(input("Pronto! Agora digite o numero que voce acha que eu pensei:  "))
if num == n:
    print("Parabens! voce acertou!")
else:
    print(f"Voce errou ): o numero que eu pensei foi {n}")