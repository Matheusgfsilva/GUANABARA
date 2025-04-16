import random
qnt = int(input("Quantos jogos voce quer gerar: "))
ljogos = []
lpalp = []
for c in range(0, qnt):
    for n in range(0, 6):
        num = random.randint(0, 60)
        if n != 0:
            while num in lpalp:
                num = random.randint(0, 60)
        lpalp.append(num)
    ljogos.append(lpalp[:])
    lpalp.clear()

for q in range(0, qnt):
    jogo = (ljogos[q])
    jogo.sort()
    print(jogo)
    