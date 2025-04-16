
nome = str(input("Digite seu nome: ")).strip()
print(f"Seu nome com as letras maiusculas eh: {nome.upper()}")
print(f"Seu nome com as letras minusculas eh: {nome.lower()}")
print(f"Seu nome tem {len(nome) - nome.count(" ")}")
print(f"Seu primeiro nome tem {len(nome.split()[0])}")

