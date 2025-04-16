rep = "S"
while rep == "S":
    tot = 0
    qnt = 0
    maior = 0
    menor = 0 
    n = int(input("Digite um numero ou digite 0 para parar: "))
    while n != 0:
        tot += n
        qnt += 1
        media = tot/qnt
        if qnt == 1:
            maior = n
            menor = n
        else: 
            if n > maior:
                maior = n
            elif n < menor:
                menor = n
        n = int(input("Digite um numero ou digite 0 para parar: "))
    print(f"A media de todos os {qnt} valores foi {media:.2f}\nO maior valor foi {maior} e o menor valor foi {menor}")
    rep = str(input("Voce quer continuar(S/N)? ")).upper()
print("FIM")