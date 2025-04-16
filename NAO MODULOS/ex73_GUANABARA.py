bras = ("Botafogo", "Palmeiras", "Flamengo", "Fortaleza", "Internacional", "Sao Paulo", "Bahia", "Cruzeiro", "Vasco da Gama", "Atletico-MG", "Gremio", "Criciuma", "Fluminense", "Vitoria", "Corinthians", "Athletico-PR", "RB Bragantino", "Juventude", "Cuiaba", "Atletico-GO")
print(f"Os 5 primeiros colocados sao: {bras[:5]}\n")
print(f"Os ultimos 4 colocados da tabela sao: {bras[-4:]}\n")
print(f"Todos os times em ordem alfabetica:\n{sorted(bras)}\n")
time = str(input("De qual time voce quer saber a posicao: ")).capitalize()
if time in bras:
    print(f"O {time} esta na {(bras.index(time)) + 1} posicao da tabela")
if time not in bras:
    print("Esse time nao esta entre os 20 colocados na tabela")





