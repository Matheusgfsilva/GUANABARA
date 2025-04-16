print("Vamos fazer um triangulo! Preciso que voce digite o comprimento de 3 lados")
l1 = float(input("Digite o comprimento do primeiro lado: "))
l2 = float(input("Digite o comprimento do segundo lado: "))
l3 = float(input("Digite o comprimento do terceiro lado: "))
if (l1 + l2 > l3) and (l1 + l3 > l2) and (l2 + l3 > l1):
    print("Eh possivel formar esse triangulo!")
else:
    print("Nao eh possivel formar esse triangulo")