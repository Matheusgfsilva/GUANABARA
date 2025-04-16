'''
total = 0
for n in range(3, 501, 6):
    total += n
print(total)
'''
total = 0
cont = 0
for n in range(1, 501):
    if (n % 3 == 0) and (n % 2 == 1):
        total += n
        cont += 1
print(total)
print(f"Tendo um total de {cont} numeros")