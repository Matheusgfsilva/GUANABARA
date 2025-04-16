'''
cidade = str(input("Digite o nome de uma cidade: ")).upper().strip()
separa = cidade.split()
if (separa[0] == "SANTO") == True:
    print("O nome da sua cidade comeca com \"santo\"")
else:
    print("O nome da sua cidade nao comeca com \"santo\"")
'''
#ou
cidade = str(input("Digite o nome de uma cidade: ")).upper().strip()
if (cidade[:5] == "SANTO") == True:
    print("O nome da sua cidade comeca com \"santo\"")
else:
    print("O nome da sua cidade nao comeca com \"santo\"")