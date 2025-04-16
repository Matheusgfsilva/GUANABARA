'''
#DICIONARIOS 
#keys = nome, idade, sexo
#values = matheus, 16, M
#itens = [('nome', 'matheus'), ('idade', 16), ('sexo', 'M')]

pessoas = {"nome": str(input("Nome: ")), "idade": 16, "sexo": "M"}
#for k, v in pessoas.items():
    #print(f"{k} = {v}")
print(pessoas["nome"])
'''
info = {}
info["Nome"] = str(input("Digite o nome do aluno: "))
info["Media"] =float(input("Digite a media do aluno: "))
while info["Media"] > 10 or info["Media"] < 0:
    info["Media"] =str(input("Digite a media valida: "))
for k, v in info.items():
    print(f"O {k} eh igual a {v}")
if info["Media"] >= 7:
    print(f"Situacao eh igual a Aprovado")
elif info["Media"] < 7: 
    print(f"Situacao eh igual a Reprovado")