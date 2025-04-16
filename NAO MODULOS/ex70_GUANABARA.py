soma = 0 
nbarato = " "
preco = -1
mais1000 = 0
cont = 0

while True:
    print("")
    cont += 1
    nome = str(input("Digite o nome do produto: "))
    preco = -1
    while preco < 0:
        preco = float(input("Digite o preco desse produto: "))
    if preco > 1000:
        mais1000 += 1
    soma += preco
    if cont == 1:
        barato = preco
    else:
        if preco < barato:
            barato = preco
            nbarato = nome
    rp = " "
    while rp not in "SN":
        rp = str(input("Quer continuar?[S/N] ")).upper().strip()[0]
    if rp == "N":
        break
print(f"O total gasto com todos os produtos foi: {soma}R$")
print(f"{mais1000} produtos custaram mais de 1000R$")
print(f"O produto mais barato foi \"{nbarato}\"")