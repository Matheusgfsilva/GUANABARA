sal = float(input("Digite seu salario: "))
if sal <= 1250:
    aum = sal * 1.1
    print(f"Voce recebeu um aumento de {(aum - sal):.2f}R$. totalizando {(aum):.2f}R$")

elif sal > 1250:
    aum = sal * 1.15
    print(f"Voce recebeu um aumento de {(aum - sal):.2f}R$. totalizando {(aum):.2f}R$")