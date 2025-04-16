term1 = int(input("Qual e o primeiro termo da sau PA: "))
rz = int(input("Qual e a razao da sua PA: "))
cont = 0
pa = term1
while cont < 10:
    pa += rz
    cont +=1
    print(pa)
