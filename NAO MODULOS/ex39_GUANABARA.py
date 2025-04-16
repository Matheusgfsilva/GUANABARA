n1 = float(input("Digite a sua primeira nota: "))
if n1 > 10 or n1 < 0:
    print("Renicie o programa e digite uma nota no intervalo de 0 a 10.")
    
else:
    n2 = float(input("Digite a sua segunda nota: "))
    if n2 > 10 or n2 < 0:
        print("Renicie o programa e digite uma nota no intervalo de 0 a 10")
    else:
        media = (n1 + n2) / 2
        if media < 5 and media > 0:
            print("Voce foi reprovado!")
        elif media >= 5 and media < 7:
            print("Voce esta de recuperacao!")
        elif media > 7 and media < 10:
            print("Parabens, voce foi aprovado!")
        else:
            print("ERROR")