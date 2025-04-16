import datetime
datetime.date.today().year
info = {"Nome": str(input("Nome: ")).capitalize(),
         "Idade": datetime.date.today().year - (int(input("Data de nascimento: "))),
          "CTPS": int(input("Carteira de trabalho (0 para \'nao tenho\'): "))}
if info["CTPS"] != 0:
        info["Aposentadoria"] = 35 - (datetime.date.today().year - int(input("Ano de contratacao: ")))
        info["Salario"] = int(input("Digite seu salario: ")) 
print()
for k, v in info.items():
        print(f"{k} tem o valor de {v}")