maior = 0
menor = 0 
for p in range(0, 5):
    peso = float(input("Digite um peso: "))
    if p == 0:
        maior = peso
        menor = peso 
    else:
        if peso > maior:
            maior = peso
        elif peso < menor:
            menor = peso

print(f"O maior peso digitado foi {maior}Kg")
print(f"O menor peso digitado foi {menor}Kg")