val = float(input("Digite o valor convencional do produto, sem descontos ou adicionais: "))
pag = int(input("FORMA DE PAGAMENTO\nDigite 1 para pagar com Dinheiro/Cheque:\nDigite 2 paga pagar a vista no cartao\nDigite 3 para parcelar em 2x no cartao\nDigite 4 para parcealr em 3x ou mais no cartao\n"))
if (pag == 1):
    print(f"Ja que voce vai pagar no dinheiro/cheque, o valor final da sua compra ficou: {val * 0.9}R$")
elif (pag == 2):
    print(f"Ja que voce vai pagar no cartao a vista, o valor final da sua compra ficou: {val * 0.95}R$")
elif (pag == 3):
    parc = (val / 2)
    print(f"Ja que voce vai pagar no cartao em 2x, o valor final da sua compra ficou: {val}R$ divido em 2 parcelas de {parc}R$")
elif (pag == 4):
    qnt = int(input("Em quantas parcelas voce quer dividir: "))
    if (qnt < 3):
        print("Voce tem que parcelar no minimo em 3x")
    parc = ((val * 1.2) / qnt)
    print(f"Ja que voce vai pagar no cartao em 3x, o valor final da sua compra ficou: {val * 1.2}R$ divido em {qnt} parcelas de {parc}R$   ")
