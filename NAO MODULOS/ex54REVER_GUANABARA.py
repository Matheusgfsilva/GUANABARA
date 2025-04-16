
from time import sleep
import datetime
menor_i = ""
maior_i = ""
totmaior = 0
totmenor = 0
nomemenor = ""
nomemaior = ""
qnt = int(input("Digite quantas pessoas voce quer verificar que sao de maiores: "))
for pessoa in range(0, qnt):
    nome = str(input("Digite seu nome: "))
    ano = int(input("Digite o ano que voce nasceu: "))
    if (datetime.date.today().year) - ano >= 18:
        nomemaior += nome + (f" ({ano})") + ", "
        totmaior += 1

    
    elif (datetime.date.today().year) - ano < 18:
        nomemenor += nome + (f" ({ano})") + ", "
        totmenor += 1

nome = str(input("Digite seu nome: "))
ano = int(input("Digite o ano que voce nasceu: "))
if (datetime.date.today().year) - ano >= 18:
    nomemaior += nome + (f" ({ano})") + "."
    totmaior += 1

elif (datetime.date.today().year) - ano < 18:
    nomemenor += nome + (f" ({ano})") + "."
    totmenor += 1


if totmenor > 1:
    print(f"Essas sao as pessoas menores de idade: {nomemenor} totalizando {totmenor} pessoas menores de idade")
elif totmenor == 0:
    print("Nao teve nenhuma pessoa menor de idade")
elif totmenor == 1:
    print(f"Essa eh a pessoa menor de idade: {nomemenor} totalizando {totmenor} pessoa menor de idade")

if totmaior > 1:
    print(f"Essas sao as pessoas maiores de idade: {nomemaior} totalizando {totmaior} pessoas maiores de idade")
elif totmaior == 0:
    print("Nao teve nenhuma pessoa maior de idade")
elif totmaior == 1:
    print(f"Essa eh a pessoa maior de idade: {nomemaior} totalizando {totmaior} pessoa maior de idade")