km = float(input("Qual eh a distancia da sua viagem em Km: "))
if km <= 200:
    val = km * 0.5
    print(f"O valor da sua viagem foi de {val}R$")
elif km > 200:
    val = km * 0.45
    print(f"O valor da sua viagem foi de {val}R$")
else:
    print("ERROR")