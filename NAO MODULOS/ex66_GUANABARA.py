qnt = 0
sm = 0
while True:
    n = int(input("Digite um numero inteiro: "))
    if n == 999:
        break
    sm += n
    qnt += 1
print(f"A soma dos {qnt} numeros foi {sm}")