ano = int(input("Digite um ano: "))
if ano < 0:
    print("Digite um ano valido")

elif (ano % 4 == 0):
    print("Esse ano eh bissexto")

elif (ano % 4 != 0):
    print("Esse ano nao eh bissexto")