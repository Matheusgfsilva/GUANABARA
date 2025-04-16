from time import sleep
def maior(lnum):
    for p, n in enumerate(lnum):
        if p == 0:
            maior = n
        else:
            if n > maior:
                maior = n
    print()
    print("Analizando valores...")
    sleep(1)
    print(f"{lnum} Foram digitados {len(lnum)} numeros\nO maior numero digitado foi {maior}")




lnum = []
while True:
    num = int(input("Digite um numero: "))
    cont = str(input("Deseja digitar mais um numero?[S/N] ")).upper()
    lnum.append(num)
    while (cont != "S") and (cont != "N"):
        cont = str(input("Digite uma letra valida![S/N] ")).upper()
    if cont == "N":
        break
maior(lnum)