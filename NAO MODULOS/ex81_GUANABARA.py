lnum = []
qnt = 0
while True:
    num = int(input("Digite um numero: "))
    lnum.append(num)
    rep = str(input("Quer digitar mais um numero?[S/N] ")).upper()
    while rep != "S" and rep != "N":
        rep = str(input("Digite uma das opcoes: [S/N] ")).upper()
    qnt += 1
    if rep == "N":
        break
    

print(f"Foram digitados {qnt} numeros")
lnum.sort(reverse= True)
print(lnum)
if 5 in lnum:   
    print(f"O numero 5 esta na lista na posicao {lnum.index(5)}")
else:
    print("O numero 5 nao esta na lista")