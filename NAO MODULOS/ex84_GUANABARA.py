'''
galera = []
dado = []
for c in range(0,2):
    dado.append(str(input("Digite seu nome: ")))
    dado.append(int(input("Digite sua idade: ")))
    galera.append(dado[:])
    dado.clear()
print(galera)
'''
#'str' object has no attribute 'clear' TENTATIVA FALHA

lgalera = []
ldados = []
qnt = 0
mai = men = 0
lmai = []
lmen = []
while True:
    ldados.append(str(input("Digite o nome: ")).capitalize())
    ldados.append(float(input("Digite o peso: ")))
    if len(lgalera) == 0:
        mai = men = ldados[1]
        lmai.append(ldados[0])
        lmen.append(ldados[0])
        #print(lmai)
        #print(lmen)
        #print(f"esse eh o primeiro maior {lmai}")
        #print(f"esse eh o primeiro menor {lmen}")
    else:
        if ldados[1] > mai:
            #print(f"{ldados[1]} > {mai}")
            lmai.clear()  
            #print("limpou")
            lmai.append(ldados[0])
            #lmai = ldados[0]
            #print(lmai)
            mai = ldados[1]
            #print(f"esse eh o {len(ldados)} maior {lmai}")
        elif ldados[1] == mai:
            #print(f"{ldados[1]} = {mai}"
            #print("Deu igual")
            lmai.append(ldados[0])
            #print(lmai)
        elif ldados[1] < men:
            #print(f"{ldados[1]} < {men}")
            lmen.clear()  
            #print("limpou")
            lmen.append(ldados[0])
            #print(lmen)
            men = ldados[1]
            #print(f"esse eh o {len(ldados)} menor {lmen}")
        elif ldados[1] == men:
            #print(f"{ldados[1]} = {men}")
            #print("Deu igual")
            lmen.append(ldados[0])
            #print(lmen)
    lgalera.append(ldados[:])
    ldados.clear()
    qnt += 1
    cont = str(input("Deseja registrar mais uma pessoa?[S/N] ")).upper()
    while (cont != "S") and (cont != "N"):
        cont = str(input("Digite uma letra valida![S/N] ")).upper()
    if cont == "N":
        break
print(f"\nVoce registrou {qnt} pessoas")
print(f"As pessoas mais leves dessa lista sao: {lmen}")
print(f"As pessoas mais pesadas dessa lista sao : {lmai}")










