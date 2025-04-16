
def repetir(rep):
    while rep != "S" and rep != "N":
        rep = str(input("Digite uma letra valida[S/N]:  ")).upper()

gols= []
tot = 0 
infos = []

while True:
    jogador = {"Nome": str(input("Nome do jogador: ")).capitalize(), "Gols": (gols.copy())}
    qnt = int(input(f"Quantos jogos {jogador["Nome"]} jogou: "))
    for i in range(0, qnt):
        gol = int(input(f"Quantos gols {jogador['Nome']} fez na partida {i + 1}: "))
        tot += gol
        gols.append(gol)
    jogador["Total"] = tot
    infos.append(jogador.copy())
    print(jogador)
    jogador.clear()
    gols.clear()

    rep = rep = str(input("Deseja repetir?[S/N] ")).upper()
    repetir(rep)
    if rep == "N":
        break
print(infos)

