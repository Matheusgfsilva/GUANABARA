
def ficha(nome="Desconhecido", gols=0):
    print(f"O jogador {nome} fez {gols} gols")

nome = str(input("Nome do jogador: "))
gols = str(input("Quantidade de gols que ele fez: "))
if len(nome) == 0 and len(gols) == 0:
    ficha()
    print(4)
elif len(nome) > 0 and len(gols) == 0:
    ficha(nome)
    print(2)
elif len(nome) == 0 and len(gols) > 0:
    ficha(gols=gols)
    print(3)
else:
    ficha(nome, gols)

