n = int(input("Digite um numero inteiro(digite 999 parar parar): "))
sm = 0
qnt = 0
while n != 999:
    sm += n
    qnt += 1
    n = int(input("Digite um numero inteiro: "))
print(f"A soma de todos os numeros digitados foi {sm}")
print(f"Voce somou {qnt} numeros")