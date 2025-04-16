frase = str(input("Digite uma frase: ")).lower().strip()
print(f"Sua frase tem {frase.lower().count("a")} letras \"a\"")
print(f"A letra \"a\" aparece pela primeira vez na posicao {(frase.find("a")) + 1}")
print(f"A letra \"a\" aparece pela ultima vez na posicao {(frase.rfind("a")) + 1}")