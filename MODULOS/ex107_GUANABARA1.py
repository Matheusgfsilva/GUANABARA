import moeda
p = float(input("Digite o preco: R$"))
print(f"A metade de {p} eh {moeda.meiar(p)}")
print(f"O dobro de {p} eh {moeda.dobrar(p)}")
print(f"Aumentando {p} em 10%, temos: {moeda.aumentar(p, 10)}")
print(f"Diminuindo {p} em 5, temos: {moeda.diminuir(p, 5)}")