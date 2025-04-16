term1 = int(input("Qual e o primeiro termo da sau PA: "))
rz = int(input("Qual e a razao da sua PA: "))
cont = 0
pa = term1

while cont < 10:
    pa += rz
    cont +=1
    print(f"{pa} \n", end="") #end = alinhar
cont = int(input("Quantos termos a mais voce quer na sua PA: "))
while cont != 0:
    while cont + 1 > 1:
        pa += rz
        cont -=1
        print(pa)
    cont = int(input("Quantos termos a mais voce quer na sua PA: "))
print("FIM")