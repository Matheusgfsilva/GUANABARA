#0 1 1 2 3 5 8
cont = 0
cmc = 0
seg = 1
prox = 0
n = int(input("Digite quantos numeros voce quer ver na sequencia de fibonacci: "))

while cont != n:
    print(prox,"→ ", end="")
    cmc = seg
    seg = prox
    prox = cmc + seg
    cont += 1
print("FIM")
    
