contagem = ("Um", "Dois", "Três", "Quatro", "Cinco", "Seis", "Sete", "Oito", "Nove", "Dez", "Onze", "Doze", "Treze", "Quatorze", "Quinze", "Dezesseis", "Dezessete", "Dezoito", "Dezenove", "Vinte")
posicao = posicao = int(input("Digite um numero entre 1 e  20: "))
while posicao not in range(1,21):
    posicao = int(input("Tente novamente! Digite um numero entre 1 e  20: "))
print(f"Voce digitou o numero {contagem[posicao - 1]}")