lnum = []
lpar = []
limp = []
while True:
    num = int(input("Digite um numero: "))
    lnum.append(num)
    rep = str(input("Quer digitar mais um numero?[S/N] ")).upper()
    while rep != "S" and rep != "N":
        rep = str(input("Digite uma das opcoes: [S/N] ")).upper()
    if rep == "N":
        break
for n in lnum:
    if n % 2 == 0:
        lpar.append(n)
    elif n % 2 == 1:
        limp.append(n)
print(lnum)
print(lpar)
print(limp)