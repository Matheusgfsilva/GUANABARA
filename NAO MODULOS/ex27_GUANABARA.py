nome = str(input("Digite seu nome completo: ")).strip()
n = nome.split()
tamanho = len(n) - 1
print(f"Seu primeiro nome eh: {n[0]}")
print(f"Seu ultimo nome eh: {n[tamanho]}")