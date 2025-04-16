todos = []
pessoa = {}
qnt = 0
media = 0
wom = []
idades = []
while True:
    print()
    pessoa.clear()
    pessoa["Nome"] = str(input("Nome: ")).capitalize()
    pessoa["Sexo"] = str(input("Sexo[M/F]: ")).upper()
    while pessoa["Sexo"] != "M" and pessoa["Sexo"] != "F":
        pessoa["Sexo"] = str(input("Digite uma letra valida[M/F]: ")).upper()
    if pessoa["Sexo"] == "F":
         wom.append(pessoa["Nome"])
    pessoa["Idade"] = int(input("Idade: "))
    idades.append(pessoa["Idade"])

    todos.append(pessoa.copy())
    qnt += 1
    media += pessoa["Idade"]
    cont = str(input("Deseja continuar?[S/N] ")).upper()
    while (cont != "S") and (cont != "N"):
            cont = str(input("Digite uma letra valida![S/N] ")).upper()
    if cont == "N":
        break
media = media/qnt
print(f"\nForam registradas {qnt} pessoas")
print(f"A media das idades foi {media:.2f}")
print(f"As mulheres registradas foram:", end=" ")
for n in wom:
     print(f"{n}", end=" ")
print()
for p in todos:
     if p["Idade"] > media:
          print(p)
