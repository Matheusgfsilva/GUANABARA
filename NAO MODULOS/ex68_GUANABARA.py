import random
cont = 0
while True:
    comp = random.randint(1, 2)
    ip = str(input("Vamos jogar  IMPAR ou PAR!\n\nDigite P para par e I para impar: ")).upper().strip()
    jog = int(input("Digite sua jogada: "))
    print(f"Computador: {comp}")
    if ip == "P":
        if ((jog + comp) % 2 == 0):
            print("\nVoce ganhou!\n\n")
            cont += 1
        if ((jog + comp) % 2 == 1):
            print("\nVoce perdeu ):")
            print(f"Voce obteve {cont} vitorias seguidas!")
            break
    if ip == "I":
        if ((jog + comp) % 2 == 0):
            print("\nVoce perdeu ):")
            print(f"Voce obteve {cont} vitorias seguidas!")
            break
        if ((jog +comp) % 2 == 1):
            print("\nVoce ganhou!\n\n")
            cont += 1