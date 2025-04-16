import moeda
p = float(input("Digite o preco: R$"))
print(f"A metade de {moeda.monetizar(p)} eh {moeda.meiar(p, True)}")
print(f"O dobro de {moeda.monetizar(p)} eh {moeda.dobrar(p, True)}")
print(f"Aumentando {moeda.monetizar(p)} em 10%, temos: {moeda.aumentar(p, 10, True)}")
print(f"Diminuindo {moeda.monetizar(p)} em 5, temos: {moeda.diminuir(p, 5, True)}")
