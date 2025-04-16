'''
nt50 = nt20 = nt10 = nt1 = 0
val = float(input("Digite o valor que voce deseja sacar: "))
while ((val - 50) >= 0):
    nt50 += 1
    val -= 50
while ((val - 20) >= 0):
    nt20 +=1
    val -= 20
while((val - 10) >= 0):
    nt10 += 1
    val -= 10
while((val - 1) >= 0):
    nt1 += 1
    val -= 1
print(f"Voce recebeu {nt50} notas de 50R$, {nt20} notas de 20R$, {nt10} notas de 10R$ e {nt1} notas de 1R$")
'''
val = float(input("Digite o valor que voce deseja sacar: "))
ced = 50
totced = 0
while True:
    if val >= ced:
        val -= ced
        totced += 1
    else:
        if totced > 0:
            print(f"Voce recebeu {totced} cedulas de {ced}R$")
        if ced == 50:
            ced = 20
        elif ced == 20:
            ced = 10
        elif ced == 10:
            ced =1
        totced = 0
        if val == 0:
            break