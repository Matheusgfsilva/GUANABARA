import random
from time import sleep
num = random.randint(1, 11)
palp = 0
print("Vou pensar em um numero de 1 ate 10\nPensando...")
sleep(2)
n = int(input("Pronto! Digite o numero que voce acha que eu pensei: "))
while n != num:
    n = int(input("ERROUU, tente novamente: "))
    palp += 1
if n == num:
    print(f"PARABENS! VOCE ACERTOU!!\nVoce precisou de {palp} palpites")