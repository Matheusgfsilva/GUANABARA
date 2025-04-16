print("Bem vindo! Voce tera que digitar 3 numeros inteiros e eu falarei qual deles eh maior que qual.")
n1 = int(input("Digite o primeiro numero inteiro: "))
n2 = int(input("Digite o segundo numero inteiro: "))
n3 = int(input("Digite o terceiro numero inteiro: "))
if n1 > n2 > n3:
    print(f"{n1} > {n2} > {n3}")
elif n1 > n3 > n2:
    print(f"{n1} > {n3} > {n2}")
elif n2 > n1 > n3:
    print(f"{n2} > {n1} > {n3}")
elif n2 > n3 > n1:
    print(f"{n2} > {n3} > {n1}")
elif n3 > n2 > n1:
    print(f"{n3} > {n2} > {n1}")
elif n3 > n1 > n2:
    print(f"{n3} > {n1} > {n2}")