import moeda
p = float(input("Digite o preco: R$"))
print(f"A metade de {moeda.monetizar(p)} eh {moeda.monetizar(moeda.meiar(p))}")
print(f"O dobro de {moeda.monetizar(p)} eh {moeda.monetizar(moeda.dobrar(p))}")
print(f"Aumentando {moeda.monetizar(p)} em 10%, temos: {moeda.monetizar(moeda.aumentar(p, 10))}")
print(f"Diminuindo {moeda.monetizar(p)} em 5, temos: {moeda.monetizar(moeda.diminuir(p, 5))}")
