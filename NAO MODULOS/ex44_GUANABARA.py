import random
from time import sleep 
jokenpo = ["pedra", "papel", "tesoura"]
comp = random.choice(jokenpo)
while True:
    jog = str(input("Vamos jogar jokenpo, digite se sua jogada: ")).lower()
    print("JO")
    sleep(0.25)
    print("KEN")
    sleep(0.25)
    print("PO!!!")
    sleep(0.25)
    print(f"computador: {comp}")
    if (comp == "pedra") and (jog == "papel"):
        print("Jogador ganhou!")
    elif (comp == "pedra") and (jog == "tesoura"):
        print("Computador ganhou!")
    elif (comp == "pedra") and (jog == "pedra"):
        print("Empate!")
    elif (comp == "papel") and (jog == "papel"):
        print("Empate!")
    elif (comp == "papel") and (jog == "tesoura"):
        print("Jogador ganhou!")
    elif (comp == "papel") and (jog == "pedra"):
        print("Computador ganhou!")
    elif (comp == "tesoura") and (jog == "papel"):
        print("Computador ganhou!")
    elif (comp == "tesoura") and (jog == "tesoura"):
        print("Empate!")
    elif (comp == "tesoura") and (jog == "pedra"):
        print("Jogador ganhou!")
    else:
        print("ERROR")
    dnv = str(input("Quer jogar de novo?[S/N] "))
    if dnv == "N":
        break