total = 0
qnt = 0 
for c in range(1, 7):
    num = int(input("Digite um numero inteiro: "))
    if num % 2 == 0:
        total += num
        qnt += 1
print(f"A soma dos numeros pares digitados foi {total}")
print(f"Foram somados {qnt} numeros")