n1 = float(input("Digite o primeiro numero: "))
n2 = float(input("Digite o segundo numero: "))
tabela = int(input("-=" * 10 + "\n[1]SOMAR\n[2]MULTIPLICAR\n[3]MAIOR\n[4]NOVOS NUMEROS\n[5]SAIR DO PROGRAMA\n" + "-=" * 10 + "\n"))
while tabela < 1 or tabela > 5:
    tabela = int(input("Digite um numero valido: "))
while tabela != 5:
        if tabela == 1:
            soma = (n1 + n2)
            print(f"A soma deu {soma}")
            n1 = float(input("Digite o primeiro numero: "))
            n2 = float(input("Digite o segundo numero: "))
            tabela = int(input("-=" * 10 + "\n[1]SOMAR\n[2]MULTIPLICAR\n[3]MAIOR\n[4]NOVOS NUMEROS\n[5]SAIR DO PROGRAMA\n" + "-=" * 10 + "\n"))
        elif tabela == 2:
            mult = (n1 * n2)
            print(f"A multiplicacao deu {mult}")
            n1 = float(input("Digite o primeiro numero: "))
            n2 = float(input("Digite o segundo numero: "))
            tabela = int(input("-=" * 10 + "\n[1]SOMAR\n[2]MULTIPLICAR\n[3]MAIOR\n[4]NOVOS NUMEROS\n[5]SAIR DO PROGRAMA\n" + "-=" * 10 + "\n"))
        elif tabela == 3:
            if n1 > n2:
                 print(f"{n1} > {n2}")
            elif n2 > n1:
                 print(f"{n2} > {n1}")
            else:
                 print(f"{n1} = {n2}") 
            n1 = float(input("Digite o primeiro numero: "))
            n2 = float(input("Digite o segundo numero: "))
            tabela = int(input("-=" * 10 + "\n[1]SOMAR\n[2]MULTIPLICAR\n[3]MAIOR\n[4]NOVOS NUMEROS\n[5]SAIR DO PROGRAMA\n" + "-=" * 10 + "\n"))
        elif tabela == 4:
            n1 = float(input("Digite o primeiro numero: "))
            n2 = float(input("Digite o segundo numero: "))
            tabela = int(input("-=" * 10 + "\n[1]SOMAR\n[2]MULTIPLICAR\n[3]MAIOR\n[4]NOVOS NUMEROS\n[5]SAIR DO PROGRAMA\n" + "-=" * 10 + "\n"))
print("xau")