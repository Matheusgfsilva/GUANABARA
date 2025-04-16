ltudo = [[], [[], []], []]
qnt = 0
while True:
    qnt += 1
    nome = str(input("Nome: ")).capitalize()
    ltudo[0].append(nome)
    nota1 = float(input("Nota 1: "))
    ltudo[1][0].append(nota1)
    nota2 = float(input("Nota 2: "))
    ltudo[1][1].append(nota2)
    media = (nota1 + nota2) / 2
    ltudo[2].append(media)
    cont = str(input("Deseja continuar?[S/N] ")).upper()
    while (cont != "S") and (cont != "N"):
            cont = str(input("Digite uma letra valida![S/N] ")).upper()
    if cont == "N":
        break
print()
print("-="*30)
print(f"No: Nomes:              Medias:")
for n in range(0, qnt):
     print(f"{(n + 1):<4}{ltudo[0][n]:<20}{ltudo[2][n]:<.2f}")
notas = 0
while notas != 999:
    notas = int(input("\nDigite o No do aluno que voce deseja ver as notas: (999 interrompe) "))
    for n in range(0, qnt):
        if (n + 1) == notas:
            print(f"Notas de {ltudo[0][n]}: [{ltudo[1][0][n]}], [{ltudo[1][1][n]}]")
            
