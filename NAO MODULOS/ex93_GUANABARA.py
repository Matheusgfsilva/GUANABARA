gols= []
tot = 0
info = {"Nome": str(input("Nome do jogador: ")).capitalize(), "Gols": gols}
qnt = int(input(f"Quantos jogos {info["Nome"]} jogou: "))
for i in range(0, qnt):
    gol = int(input(f"Quantos gols {info['Nome']} fez na partida {i + 1}: "))
    tot += gol
    gols.append(gol)
info["Total"] = tot
print(f"\nO jogador {info['Nome']} jogou {qnt} partidas")
cont = 1
for v in info["Gols"]:
    print(f"Na partida {cont}, fez {v} gols")
    cont += 1

media = info["Total"]/qnt
print(f"\nFoi um total de {info['Total']} gols, com uma media de {media:.2f} gols por partida")

