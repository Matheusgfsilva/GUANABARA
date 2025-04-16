maior = 0
hm = 0
mlhr_20 = 0
while True:
    idade = int(input("Digite sua idade: "))
    sexo = " "
    while sexo not in "MF":
        sexo = str(input("Digite seu sexo[M/F]: ")).strip().upper()

    if (idade > 18):
        maior += 1
    if (sexo == "M"):
        hm += 1
    if ((sexo == "F") and (idade < 20)):
        mlhr_20 += 1
    print("")
    rp = " "
    while rp not in "SN":
        rp = str(input("Voce deseja cadastrar mais uma pessoa?[S/N] ")).upper().strip()
    print("")
    if rp == "N":
        break

print(f"{maior} pessoas tem mais de 18 anos")
print(f"{hm} pessoas sao homens")
print(f"{mlhr_20} mulheres tem menos de 20 anos")