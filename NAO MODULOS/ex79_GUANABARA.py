lnum = []
while True:
    num = int(input("Digite um numero: "))
    while True:
        if num in lnum:
            num = int(input("Esse numero ja esta na lista Digite outro numero: "))
        elif num not in lnum:
            break
    lnum.append(num)
    cont = str(input("Quer continuar?[S/N] ")).upper()
    if cont == "N":
        break
lnum.sort()
print(lnum)
