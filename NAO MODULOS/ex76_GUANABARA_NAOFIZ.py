itens = ("Berco", 800,
          "Comoda", 1300,
          "Chupeta", 20,
          "Guarda-roupa", 2000,
          "Quarto completo", 5000,
          "Roupinha", 50,
          "Banheira", 250,
          "Cadeirinha", 370)
for c in range(0, len(itens), 2):
    print(f'{itens[c]:.<34} ', end='')
    print(f'R$ {itens[c+1]:>7.2f}')
print('-'*45)