s_idade = 0
oldman = 0
oldnome = ""
totwom20 = 0
for p in range(0,4):
    nome = str(input("\nDigite seu nome: "))
    idade = int(input("Digite idade: "))
    sexo = str(input("Digite seu sexo (M para masculino e F para femenino): ")).upper()
    s_idade += idade
    if sexo == "M":
        if idade > oldman:
            oldman = idade
            oldnome = nome
    if sexo == "F":
        if idade < 20:
            totwom20 += 1
media = (s_idade / 4)
print(f"A medida da idade do grupo eh {media} anos.")
print(f"O nome do homem mais velho eh {oldnome.capitalize()}")
print(f"No grupo tem {totwom20} mulheres com menos de 20 anos")