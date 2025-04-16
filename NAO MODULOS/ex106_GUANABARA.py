from time import sleep
def linhas(msg):
    print(f"~" * (len(msg) + 2))
    print(f" {msg:^}")
    print(f"~" * (len(msg) + 2))
def ajudar(proc):
    help(proc)
    print()


while True:
    linhas("SISTEMA DE AJUDA PyHELP")
    procurar = str(input("Funcao ou biblioteca > "))
    if procurar == "FIM":
        break
    sleep(1)
    linhas(f"Acessando o manual do comando \"{procurar}\"...")
    sleep(1)
    ajudar(procurar)
print("Programa encerrado")