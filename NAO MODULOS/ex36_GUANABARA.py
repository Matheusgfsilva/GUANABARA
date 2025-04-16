sal = float(input("Digite o valor do seu salario: "))
casa = float(input("Digite o valor da casa que voce deseja financiar: "))
tmp = int(input("Digite em quantos meses voce deseja pagar esse financiamento: "))
prestacao = (casa / tmp)
if (prestacao <= (0.3 * sal)):
    print(f"Parabens, seu financiamento foi aprovado! Voce ira comprar a casa de {casa}R$ em {tmp} prestacoes de {prestacao:.2f}R$")
else:
    print(f"Seu financiamento nao foi aprovado pois a prestacao de {prestacao:.2f}R$ corresponde a mais do que 30% do seu salario")