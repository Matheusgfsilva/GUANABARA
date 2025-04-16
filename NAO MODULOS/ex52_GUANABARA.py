
div = 0
num = int(input("Digite um numero e verificaremos se ele eh primo: "))
for n in range(1, num+1):
    if (num % n == 0):
        div += 1
if div == 2:
    print("Esse numero eh primo")
else:
    print("Esse numero nao eh primo")